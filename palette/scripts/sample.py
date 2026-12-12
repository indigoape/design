# /// script
# requires-python = ">=3.12"
# dependencies = ["pillow==13.0.0"]
# ///
"""Sample hand-picked regions of the reference photos.

Usage: uv run palette/scripts/sample.py <photos_dir> <out_dir>

Reads regions.json and photos.json beside this script, and the photos fetch.py downloaded.
Each region is a box in pixels of the downloaded rendition. The raw value is the median of
each channel over the box, rounded to the nearest whole number (a half rounds up), after
converting the photo to sRGB. A region with "hue" keeps only the pixels whose HSV hue
(degrees) is in that range and whose saturation is over "sat" (used for thin road lines and
for the bird against the sky).

The script stops if a downloaded photo is not the one photos.json pins (the original's
SHA-1 on Commons, and the rendition's width, height and SHA-256), because the boxes would
then be in the wrong place or on different pixels.

Writes to <out_dir>: samples.json, sources.md (the two tables in candidates.md) and
overlay_<photo>.png (the boxes drawn on each photo, to check them by eye).
"""

from __future__ import annotations

import colorsys
import hashlib
import io
import json
import math
import statistics
import sys
from pathlib import Path

from PIL import Image, ImageCms, ImageDraw

HERE = Path(__file__).parent
SRGB = ImageCms.createProfile("sRGB")
SRGB_NAME = "sRGB IEC61966-2.1"
MAGENTA = (255, 0, 255)
Pixel = tuple[int, int, int]


def check_pin(key: str, entry: dict, found: tuple) -> None:
    """Stop if the downloaded photo is not the version, size and bytes that photos.json pins."""
    names = ("sha1", "width", "height", "rendition_sha256")
    pinned = tuple(entry.get(name) for name in names)
    if pinned != found:
        message = (
            f"{key}: photos.json pins {names} = {pinned} but the downloaded photo is {found}. "
            "Fetch it again with fetch.py, or see its --pin option."
        )
        raise ValueError(message)


def load(photos_dir: Path, key: str, entry: dict) -> tuple[Image.Image, str]:
    """Open a pinned photo as sRGB; say which colour profile it carried."""
    path = photos_dir / key / "image.jpg"
    image = Image.open(path)
    meta = json.loads((photos_dir / key / "meta.json").read_text(encoding="utf-8"))
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    check_pin(key, entry, (meta.get("sha1"), *image.size, digest))
    icc = image.info.get("icc_profile")
    if not icc:
        if image.mode == "RGB":
            return image, "no profile (taken as sRGB)"
        return image.convert("RGB"), f"no profile ({image.mode} converted by Pillow's formula)"
    profile = ImageCms.ImageCmsProfile(io.BytesIO(icc))
    name = ImageCms.getProfileDescription(profile).strip()
    if name == SRGB_NAME and image.mode == "RGB":
        return image, name
    # Any other profile is applied, even one whose name contains "sRGB": only the standard
    # profile is taken to be plain sRGB. It is applied to the picture as stored (it may be
    # CMYK or grey), not after a conversion to RGB that the profile knows nothing about.
    return ImageCms.profileToProfile(image, profile, SRGB, outputMode="RGB"), f"{name}, converted"


def keep(pixel: Pixel, region: dict) -> bool:
    """Apply the region's hue and saturation filter, if it has one."""
    if "hue" not in region:
        return True
    hue, sat, _ = colorsys.rgb_to_hsv(pixel[0] / 255, pixel[1] / 255, pixel[2] / 255)
    low, high = region["hue"]
    return low <= hue * 360 <= high and sat > region["sat"]


def filter_text(region: dict) -> str:
    """Describe the region's hue and saturation filter."""
    if "hue" not in region:
        return "none"
    return f"hue {region['hue'][0]}-{region['hue'][1]}, sat > {region['sat']}"


def sample(image: Image.Image, region: dict) -> dict:
    """Return the region with its median colour added."""
    x0, y0, x1, y1 = box = tuple(region["box"])
    width, height = image.size
    if not (0 <= x0 < x1 <= width and 0 <= y0 < y1 <= height):
        message = f"{region['id']}: box {box} is not a box inside the {width} x {height} image"
        raise ValueError(message)
    pixels = [p for p in image.crop(box).get_flattened_data() if keep(p, region)]
    if not pixels:
        message = (
            f"{region['id']}: no pixel in box {box} of {region['photo']} passes the filter "
            f"({filter_text(region)})"
        )
        raise ValueError(message)
    # A median of whole numbers is a whole number or a half; a half rounds up.
    median = [math.floor(statistics.median(channel) + 0.5) for channel in zip(*pixels, strict=True)]
    return {**region, "pixels": len(pixels), "hex": "#{:02X}{:02X}{:02X}".format(*median)}


def cell(text: object) -> str:
    """Make text safe for a Markdown table cell."""
    return str(text).replace("|", "\\|")


def sources_md(photos_dir: Path, photos: dict[str, dict], samples: list[dict]) -> str:
    """Render the photo table and the sample table; stop if a photo has no licence recorded."""
    refs = {key: f"P{number}" for number, key in enumerate(photos, start=1)}
    lines = [
        "| Ref | Photo (Wikimedia Commons) | Author | Licence |",
        "| --- | --- | --- | --- |",
    ]
    for key in photos:
        meta = json.loads((photos_dir / key / "meta.json").read_text(encoding="utf-8"))
        if not meta.get("licence"):
            message = f"{key}: Commons gives no licence for {meta['title']!r}; do not use it"
            raise ValueError(message)
        title = cell(meta["title"].removeprefix("File:").rsplit(".", 1)[0])
        licence = cell(meta["licence"])
        if meta["licence_url"]:
            licence = f"[{licence}]({meta['licence_url']})"
        author = cell(meta["author"])
        lines.append(f"| {refs[key]} | [{title}]({meta['page']}) | {author} | {licence} |")
    lines += [
        "",
        "| Candidate | Photo | Surface | Box (x0, y0, x1, y1) | Filter | Pixels | Raw median |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for row in samples:
        surface = cell(row["surface"]) + (" (**start**)" if row.get("start") else "")
        box = ", ".join(str(value) for value in row["box"])
        lines.append(
            f"| {cell(row['candidate'])} | {refs[row['photo']]} | {surface} | {box} | "
            f"{filter_text(row)} | {row['pixels']} | `{row['hex']}` |"
        )
    return "\n".join(lines) + "\n"


def main() -> int:
    """Sample every region and write the results."""
    photos_dir, out_dir = Path(sys.argv[1]), Path(sys.argv[2])
    out_dir.mkdir(parents=True, exist_ok=True)
    photos = json.loads((HERE / "photos.json").read_text(encoding="utf-8"))
    regions = json.loads((HERE / "regions.json").read_text(encoding="utf-8"))
    images: dict[str, tuple[Image.Image, str]] = {}
    overlays: dict[str, Image.Image] = {}
    samples = []
    for region in regions:
        key = region["photo"]
        if key not in images:
            images[key] = load(photos_dir, key, photos[key])
            overlays[key] = images[key][0].copy()
        image, profile = images[key]
        row = {**sample(image, region), "profile": profile}
        samples.append(row)
        sys.stdout.write(f"{row['id']:24s} {key:18s} {row['pixels']:7d} px  {row['hex']}\n")
        draw = ImageDraw.Draw(overlays[key])
        draw.rectangle(tuple(region["box"]), outline=MAGENTA, width=3)
        draw.text((region["box"][0] + 4, region["box"][1] + 4), region["id"], fill=MAGENTA)
    for key, overlay in overlays.items():
        overlay.thumbnail((1000, 1000))
        overlay.save(out_dir / f"overlay_{key}.png")
    (out_dir / "samples.json").write_text(json.dumps(samples, indent=2), encoding="utf-8")
    (out_dir / "sources.md").write_text(sources_md(photos_dir, photos, samples), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
