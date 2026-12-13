# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///
"""Download the font files named in fonts.json into a folder outside the repo.

Fonts are never committed. Each file comes from the google/fonts repository at a pinned
commit, and is checked against the SHA-256 in fonts.json.

    uv run covers/scripts/fetch_fonts.py DIR           # download and check
    uv run covers/scripts/fetch_fonts.py DIR --pin     # download and write the hashes
"""

import hashlib
import json
import sys
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).parent
MANIFEST = HERE / "fonts.json"


def main() -> None:
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    out = Path(sys.argv[1])
    pin = "--pin" in sys.argv[2:]
    out.mkdir(parents=True, exist_ok=True)
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    base = f"https://raw.githubusercontent.com/google/fonts/{data['commit']}/"
    for font in data["files"]:
        dest = out / Path(font["path"]).relative_to("ofl")
        dest.parent.mkdir(parents=True, exist_ok=True)
        if not dest.exists():
            url = base + urllib.parse.quote(font["path"])
            with urllib.request.urlopen(url, timeout=60) as resp:  # noqa: S310 (fixed host)
                dest.write_bytes(resp.read())
        digest = hashlib.sha256(dest.read_bytes()).hexdigest()
        if pin:
            font["sha256"] = digest
        elif digest != font.get("sha256"):
            sys.exit(f"{dest.name}: SHA-256 {digest} does not match fonts.json")
        print(f"{dest.relative_to(out)}  {digest[:12]}")
    if pin:
        MANIFEST.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
