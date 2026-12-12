# /// script
# requires-python = ">=3.12"
# dependencies = ["httpx>=0.28"]
# ///
"""Download the reference photos from Wikimedia Commons into a scratch folder.

Usage: uv run palette/scripts/fetch.py <photos_dir> [--pin]

Reads photos.json beside this script: for each key, the Commons file title and a pin (the
SHA-1 of the file on Commons, and the width and height of the rendition that was sampled).
For each photo it writes <photos_dir>/<key>/image.jpg (the 1280 px rendition, or the
original where that is smaller) and <photos_dir>/<key>/meta.json (page URL, author,
licence, SHA-1, rendition size). Photos are never committed: point <photos_dir> at a folder
outside the repo.

The script stops if Commons no longer has what photos.json pins, because the sampling
boxes are in pixels of that exact picture. With --pin it writes what Commons has now into
photos.json instead: use it to add a photo, or to accept a new version on purpose, and
check the boxes afterwards.
"""

from __future__ import annotations

import json
import re
import sys
import time
from pathlib import Path

import httpx

API = "https://commons.wikimedia.org/w/api.php"
HEADERS = {"User-Agent": "palette-research-script/0.1 (generic client)"}
WIDTH = 1280
PAUSE_S = 3.0
RETRIES = 6
TOO_MANY_REQUESTS = 429
HERE = Path(__file__).parent
PIN = ("sha1", "width", "height")


def get(
    client: httpx.Client, url: str, params: dict[str, str | int] | None = None
) -> httpx.Response:
    """GET a URL, waiting and retrying when Commons says to slow down."""
    for attempt in range(RETRIES):
        response = client.get(url, params=params)
        if response.status_code != TOO_MANY_REQUESTS:
            response.raise_for_status()
            return response
        time.sleep(15 * (attempt + 1))
    message = f"rate limited: {url}"
    raise RuntimeError(message)


def strip_html(text: str | None) -> str:
    """Drop tags and squeeze white space."""
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", text or "")).strip()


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


def check_pin(key: str, entry: dict, meta: dict) -> None:
    """Stop if Commons no longer has the file version and rendition size that were sampled."""
    pinned = {name: entry.get(name) for name in PIN}
    found = {name: meta[name] for name in PIN}
    if pinned != found:
        message = (
            f"{key}: photos.json pins {pinned} but Commons has {found}. The sampling boxes "
            "were picked on the pinned picture. If the change is meant, run again with --pin "
            "and check the boxes in regions.json."
        )
        raise ValueError(message)


def fetch_one(client: httpx.Client, meta: dict, folder: Path) -> None:
    """Download one photo, unless this version of it is already there; write its metadata."""
    image, record = folder / "image.jpg", folder / "meta.json"
    have = None
    if image.exists() and record.exists():
        have = json.loads(record.read_text(encoding="utf-8")).get("sha1")
    if have != meta["sha1"]:
        folder.mkdir(parents=True, exist_ok=True)
        time.sleep(PAUSE_S)
        image.write_bytes(get(client, meta["sampled_rendition"]).content)
    record.write_text(json.dumps(meta, indent=2), encoding="utf-8")


def main() -> int:
    """Check every photo in photos.json against Commons and fetch those not already there."""
    photos_dir = Path(sys.argv[1])
    pin = "--pin" in sys.argv[2:]
    listing = HERE / "photos.json"
    photos = json.loads(listing.read_text(encoding="utf-8"))
    with httpx.Client(headers=HEADERS, timeout=60, follow_redirects=True) as client:
        for key, entry in photos.items():
            meta = describe(client, key, entry["title"])
            if pin:
                entry.update({name: meta[name] for name in PIN})
            else:
                check_pin(key, entry, meta)
            fetch_one(client, meta, photos_dir / key)
            sys.stdout.write(f"ok   {key}: {meta['licence']}, {meta['author']}\n")
            time.sleep(PAUSE_S)
    if pin:
        listing.write_text(
            json.dumps(photos, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
