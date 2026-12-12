# /// script
# requires-python = ">=3.12"
# dependencies = ["pillow>=13"]
# ///
"""Sample hand-picked regions of the reference photos.

Usage: uv run palette/scripts/sample.py <photos_dir> <out_dir>

Reads regions.json and photos.json beside this script, and the photos fetch.py downloaded.
Each region is a box in pixels of the downloaded rendition. The raw value is the median of
each channel over the box, after converting the photo to sRGB. A region with "hue" keeps
only the pixels whose HSV hue (degrees) is in that range and whose saturation is over "sat"
(used for thin road lines and for the bird against the sky).

Writes to <out_dir>: samples.json, sources.md (the two tables in candidates.md) and
overlay_<photo>.png (the boxes drawn on each photo, to check them by eye).
"""

from __future__ import annotations

import colorsys
import io
import json
import statistics
import sys
from pathlib import Path

from PIL import Image, ImageCms, ImageDraw

HERE = Path(__file__).parent
SRGB = ImageCms.createProfile("sRGB")
MAGENTA = (255, 0, 255)
Pixel = tuple[int, int, int]


def load(photos_dir: Path, key: str) -> tuple[Image.Image, str]:
    """Open a photo as sRGB; say which colour profile it carried."""
    image = Image.open(photos_dir / key / "image.jpg")
    icc = image.info.get("icc_profile")
    image = image.convert("RGB")
    if not icc:
        return image, "no profile (taken as sRGB)"
    profile = ImageCms.ImageCmsProfile(io.BytesIO(icc))
    name = ImageCms.getProfileDescription(profile).strip()
    if "sRGB" in name:
        return image, name
    return ImageCms.profileToProfile(image, profile, SRGB, outputMode="RGB"), f"{name}, converted"


def keep(pixel: Pixel, region: dict) -> bool:
    """Apply the region's hue and saturation filter, if it has one."""
    if "hue" not in region:
        return True
    hue, sat, _ = colorsys.rgb_to_hsv(pixel[0] / 255, pixel[1] / 255, pixel[2] / 255)
    low, high = region["hue"]
    return low <= hue * 360 <= high and sat > region["sat"]


def sample(image: Image.Image, region: dict) -> dict:
    """Return the region with its median colour added."""
    box = tuple(region["box"])
    if box[2] > image.size[0] or box[3] > image.size[1]:
        message = f"{region['id']}: box {box} is outside the {image.size} image"
        raise ValueError(message)
    pixels = [p for p in image.crop(box).get_flattened_data() if keep(p, region)]
    median = [int(statistics.median(channel)) for channel in zip(*pixels, strict=True)]
    return {**region, "pixels": len(pixels), "hex": "#{:02X}{:02X}{:02X}".format(*median)}


def sources_md(photos_dir: Path, photos: dict[str, str], samples: list[dict]) -> str:
    """Render the photo table and the sample table."""
    refs = {key: f"P{number}" for number, key in enumerate(photos, start=1)}
    lines = [
        "| Ref | Photo (Wikimedia Commons) | Author | Licence |",
        "| --- | --- | --- | --- |",
    ]
    for key in photos:
        meta = json.loads((photos_dir / key / "meta.json").read_text(encoding="utf-8"))
        title = meta["title"].removeprefix("File:").rsplit(".", 1)[0]
        licence = meta["licence"]
        if meta["licence_url"]:
            licence = f"[{licence}]({meta['licence_url']})"
        lines.append(f"| {refs[key]} | [{title}]({meta['page']}) | {meta['author']} | {licence} |")
    lines += [
        "",
        "| Candidate | Photo | Surface | Box (x0, y0, x1, y1) | Filter | Pixels | Raw median |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for row in samples:
        surface = row["surface"] + (" (**start**)" if row.get("start") else "")
        box = ", ".join(str(value) for value in row["box"])
        hue = f"hue {row['hue'][0]}-{row['hue'][1]}, sat > {row['sat']}" if "hue" in row else "none"
        lines.append(
            f"| {row['candidate']} | {refs[row['photo']]} | {surface} | {box} | {hue} | "
            f"{row['pixels']} | `{row['hex']}` |"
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
            images[key] = load(photos_dir, key)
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
