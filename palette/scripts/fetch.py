# /// script
# requires-python = ">=3.12"
# dependencies = ["httpx>=0.28"]
# ///
"""Download the reference photos from Wikimedia Commons into a scratch folder.

Usage: uv run palette/scripts/fetch.py <photos_dir>

Reads photos.json (key -> Commons file title) beside this script. For each photo it writes
<photos_dir>/<key>/image.jpg (the 1280 px rendition, or the original where that is smaller)
and <photos_dir>/<key>/meta.json (page URL, author, licence). Photos are never committed:
point <photos_dir> at a folder outside the repo.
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


def fetch_one(client: httpx.Client, key: str, title: str, folder: Path) -> dict[str, object]:
    """Download one photo and its metadata; return the metadata."""
    params: dict[str, str | int] = {
        "action": "query",
        "format": "json",
        "titles": title,
        "prop": "imageinfo",
        "iiprop": "extmetadata|size|url",
        "iiurlwidth": WIDTH,
    }
    page = next(iter(get(client, API, params).json()["query"]["pages"].values()))
    info = page["imageinfo"][0]
    extra = info.get("extmetadata", {})
    meta: dict[str, object] = {
        "key": key,
        "title": page["title"],
        "page": info["descriptionurl"],
        "author": strip_html(extra.get("Artist", {}).get("value")),
        "licence": extra.get("LicenseShortName", {}).get("value"),
        "licence_url": extra.get("LicenseUrl", {}).get("value"),
        "date": strip_html(extra.get("DateTimeOriginal", {}).get("value")),
        "description": strip_html(extra.get("ImageDescription", {}).get("value"))[:300],
        "original_size": [info["width"], info["height"]],
        "sampled_rendition": info.get("thumburl", info["url"]),
    }
    folder.mkdir(parents=True, exist_ok=True)
    time.sleep(PAUSE_S)
    (folder / "image.jpg").write_bytes(get(client, str(meta["sampled_rendition"])).content)
    (folder / "meta.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
    return meta


def main() -> int:
    """Fetch every photo in photos.json that is not already there."""
    photos_dir = Path(sys.argv[1])
    photos = json.loads((HERE / "photos.json").read_text(encoding="utf-8"))
    with httpx.Client(headers=HEADERS, timeout=60, follow_redirects=True) as client:
        for key, title in photos.items():
            folder = photos_dir / key
            if (folder / "meta.json").exists():
                sys.stdout.write(f"have {key}\n")
                continue
            meta = fetch_one(client, key, title, folder)
            sys.stdout.write(f"ok   {key}: {meta['licence']}, {meta['author']}\n")
            time.sleep(PAUSE_S)
    return 0


if __name__ == "__main__":
    sys.exit(main())
