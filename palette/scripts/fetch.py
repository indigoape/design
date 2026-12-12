# /// script
# requires-python = ">=3.12"
# dependencies = ["httpx==0.29.0"]
# ///
"""Download the reference photos from Wikimedia Commons into a scratch folder.

Usage: uv run palette/scripts/fetch.py <photos_dir> [--pin]

Reads photos.json beside this script: for each key, the Commons file title and a pin (the
SHA-1 of the original file on Commons, the width and height of the rendition that was
sampled, and the SHA-256 of that rendition's bytes).
For each photo it writes <photos_dir>/<key>/image.jpg (the 1280 px rendition, or the
original where that is smaller) and <photos_dir>/<key>/meta.json (page URL, author,
licence, SHA-1, rendition size). Photos are never committed: point <photos_dir> at a folder
outside the repo.

The script stops if Commons no longer has what photos.json pins, because the sampling
boxes are in pixels of that exact picture. A copy already in <photos_dir> is kept only if
its bytes match the pin; a copy that does not match is deleted. With --pin the script
downloads every photo fresh and writes what Commons has now into photos.json, after each
photo: use it to add a photo, or to accept a new version or a re-made rendition on purpose,
and check the boxes afterwards.

Wikimedia asks automated clients for a User-Agent with a way to contact them. This one
names the project's public repository and nothing personal.
"""

from __future__ import annotations

import hashlib
import html
import json
import re
import sys
import time
from pathlib import Path

import httpx

API = "https://commons.wikimedia.org/w/api.php"
USER_AGENT = "indigoape-design-palette/0.2 (https://github.com/indigoape/design)"
HEADERS = {"User-Agent": USER_AGENT}
WIDTH = 1280
PAUSE_S = 3.0
RETRIES = 6
BACKOFF_S = 15
LONGEST_WAIT_S = 300
FORBIDDEN = 403
TOO_MANY_REQUESTS = 429
SERVER_ERROR = 500
HERE = Path(__file__).parent
BEFORE_DOWNLOAD = ("sha1", "width", "height")
PIN = (*BEFORE_DOWNLOAD, "rendition_sha256")


def wait_for(response: httpx.Response | None, attempt: int) -> float:
    """Seconds to wait before trying again: the server's Retry-After, or a growing pause."""
    asked = response.headers.get("Retry-After", "") if response is not None else ""
    if asked.isdigit():
        return min(float(asked), LONGEST_WAIT_S)
    return BACKOFF_S * (attempt + 1)


def get(
    client: httpx.Client, url: str, params: dict[str, str | int] | None = None
) -> httpx.Response:
    """GET a URL, retrying on a rate limit, a server error or a dropped connection."""
    problem = "no attempt made"
    for attempt in range(RETRIES):
        response = None
        try:
            response = client.get(url, params=params)
        except httpx.TransportError as error:
            problem = f"{type(error).__name__}: {error}"
        else:
            status = response.status_code
            if status == FORBIDDEN:
                message = (
                    f"HTTP 403 for {url}. Wikimedia may have rejected the User-Agent "
                    f"({client.headers.get('User-Agent')!r}): its policy asks for one that "
                    "says how to contact you. Change USER_AGENT in this script if so."
                )
                raise RuntimeError(message)
            if status != TOO_MANY_REQUESTS and status < SERVER_ERROR:
                response.raise_for_status()
                return response
            problem = f"HTTP {status}"
        if attempt + 1 < RETRIES:
            time.sleep(wait_for(response, attempt))
    message = f"gave up after {RETRIES} tries ({problem}): {url}"
    raise RuntimeError(message)


def strip_html(text: str | None) -> str:
    """Drop tags, then turn entities such as &amp; into characters, and squeeze white space."""
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", text or ""))).strip()


def describe(client: httpx.Client, key: str, title: str) -> dict:
    """Ask Commons about one file; return its metadata, or say clearly what is wrong."""
    params: dict[str, str | int] = {
        "action": "query",
        "format": "json",
        "titles": title,
        "redirects": 1,
        "prop": "imageinfo",
        "iiprop": "extmetadata|size|url|sha1|timestamp",
        "iiurlwidth": WIDTH,
    }
    pages = list(get(client, API, params).json().get("query", {}).get("pages", {}).values())
    if not pages:
        message = f"{key}: Commons returned no page for {title!r}"
        raise LookupError(message)
    page = pages[0]
    if "invalid" in page:
        reason = page.get("invalidreason", "no reason given")
        message = f"{key}: {title!r} is not a valid title ({reason})"
        raise LookupError(message)
    if "missing" in page:
        message = f"{key}: Commons has no page called {title!r}"
        raise LookupError(message)
    if not page.get("imageinfo"):
        message = f"{key}: the page {page.get('title', title)!r} has no image"
        raise LookupError(message)
    info = page["imageinfo"][0]
    extra = info.get("extmetadata", {})
    # Commons does not scale a picture up: one narrower than WIDTH is served as it is, even
    # though the API reports a WIDTH-wide rendition for it.
    scaled = info["width"] > WIDTH and "thumbwidth" in info
    return {
        "key": key,
        "title": page["title"],
        "page": info["descriptionurl"],
        "author": strip_html(extra.get("Artist", {}).get("value")),
        "licence": extra.get("LicenseShortName", {}).get("value"),
        "licence_url": extra.get("LicenseUrl", {}).get("value"),
        "date": strip_html(extra.get("DateTimeOriginal", {}).get("value")),
        "description": strip_html(extra.get("ImageDescription", {}).get("value"))[:300],
        "original_size": [info["width"], info["height"]],
        "sha1": info["sha1"],
        "uploaded": info["timestamp"],
        "sampled_rendition": info.get("thumburl", info["url"]),
        "width": info["thumbwidth"] if scaled else info["width"],
        "height": info["thumbheight"] if scaled else info["height"],
    }


def check_pin(key: str, entry: dict, meta: dict, names: tuple[str, ...], folder: Path) -> None:
    """Stop if what Commons has differs from the pin, for the named parts of the pin.

    Any copy already in the folder is deleted first, so that a photo which does not match
    its pin is never left behind to be sampled or pinned later.
    """
    pinned = {name: entry.get(name) for name in names}
    found = {name: meta[name] for name in names}
    if pinned != found:
        for name in ("image.jpg", "meta.json"):
            (folder / name).unlink(missing_ok=True)
        message = (
            f"{key}: photos.json pins {pinned} but Commons has {found}. The sampling boxes "
            "were picked on the pinned picture. If the change is meant, run again with --pin "
            "and check the boxes in regions.json."
        )
        raise ValueError(message)


def rendition(client: httpx.Client, entry: dict, meta: dict, folder: Path, *, fresh: bool) -> bytes:
    """Return the rendition's bytes: the cached copy if it matches the pin, else a download.

    The cached copy is used only if its SHA-256 is the pinned one, which also means it has
    the pinned size. With fresh=True (--pin) the cached copy is never used.
    """
    image = folder / "image.jpg"
    if not fresh and image.exists():
        data = image.read_bytes()
        if hashlib.sha256(data).hexdigest() == entry.get("rendition_sha256"):
            return data
    time.sleep(PAUSE_S)
    return get(client, meta["sampled_rendition"]).content


def main() -> int:
    """Check every photo in photos.json against Commons and fetch those not already there."""
    photos_dir = Path(sys.argv[1])
    pin = "--pin" in sys.argv[2:]
    listing = HERE / "photos.json"
    photos = json.loads(listing.read_text(encoding="utf-8"))
    with httpx.Client(headers=HEADERS, timeout=60, follow_redirects=True) as client:
        for key, entry in photos.items():
            folder = photos_dir / key
            meta = describe(client, key, entry["title"])
            if not pin:
                check_pin(key, entry, meta, BEFORE_DOWNLOAD, folder)
            data = rendition(client, entry, meta, folder, fresh=pin)
            meta["rendition_sha256"] = hashlib.sha256(data).hexdigest()
            if pin:
                entry.update({name: meta[name] for name in PIN})
                text = json.dumps(photos, indent=2, ensure_ascii=False) + "\n"
                listing.write_text(text, encoding="utf-8")
            else:
                check_pin(key, entry, meta, PIN, folder)
            # Only a photo that matches its pin is written, with its metadata after it.
            folder.mkdir(parents=True, exist_ok=True)
            (folder / "image.jpg").write_bytes(data)
            (folder / "meta.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
            sys.stdout.write(f"ok   {key}: {meta['licence']}, {meta['author']}\n")
            time.sleep(PAUSE_S)
    return 0


if __name__ == "__main__":
    sys.exit(main())
