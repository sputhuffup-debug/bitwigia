"""Draw outlined areas on captured screenshots.

Takes a raw screenshot from a module's images/ folder and writes copies with one area
outlined (the rest dimmed), or with every area outlined and labelled. Re-run after
re-capturing the source image:

    python scripts/annotate_shots.py

Coordinates are in the source image's pixels (1600 x 1000 captures).
"""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent

ORANGE = (255, 112, 40)
COLOURS = {
    "orange": ORANGE,
    "teal": (40, 210, 200),
    "pink": (255, 80, 150),
    "yellow": (255, 210, 60),
    "violet": (160, 140, 255),
    "green": (110, 220, 90),
    "blue": (70, 160, 255),
    "white": (240, 240, 240),
}


def font(size: int) -> ImageFont.FreeTypeFont:
    for name in ("arialbd.ttf", "DejaVuSans-Bold.ttf", "Arial Bold.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def label(draw: ImageDraw.ImageDraw, box, text: str, colour, size: int = 26, where="inside"):
    """Draw a filled tag with dark text: inside the box's top-left corner, centred, just
    below or above the box, or at an (x, y) position."""
    f = font(size)
    l, t, r, b = draw.textbbox((0, 0), text, font=f)
    tw, th = r - l, b - t
    pad = 8
    x0, y0, x1, y1 = box
    if where == "centre":
        x = (x0 + x1 - tw) / 2 - pad
        y = (y0 + y1 - th) / 2 - pad
    elif where == "below":
        x = x0 + 10
        y = y1 + 6
    elif where == "above":
        x = x0 + 10
        y = y0 - th - 2 * pad - 6
    elif isinstance(where, tuple):
        x, y = where
    else:
        x = x0 + 10
        y = y0 + 10
    draw.rounded_rectangle((x, y, x + tw + 2 * pad, y + th + 2 * pad), radius=6, fill=colour)
    draw.text((x + pad - l, y + pad - t), text, font=f, fill=(20, 20, 22))


def outline_one(src: Image.Image, box, text: str, where="inside", size: int = 26) -> Image.Image:
    """Dim everything outside `box`, then draw a thick orange border and a tag."""
    shade = Image.new("RGBA", src.size, (0, 0, 0, 160))
    ImageDraw.Draw(shade).rectangle(box, fill=(0, 0, 0, 0))
    base = Image.alpha_composite(src.convert("RGBA"), shade)
    draw = ImageDraw.Draw(base)
    draw.rectangle(box, outline=ORANGE, width=5)
    label(draw, box, text, ORANGE, size=size, where=where)
    return base.convert("RGB")


def outline_all(src: Image.Image, areas) -> Image.Image:
    base = src.convert("RGB")
    draw = ImageDraw.Draw(base)
    for area in areas:
        draw.rectangle(area["box"], outline=COLOURS[area["colour"]], width=4)
    for area in areas:
        label(draw, area["box"], area["label"], COLOURS[area["colour"]], size=area.get("size", 22),
              where=area.get("overview_where", "inside"))
    return base


# Areas of the Bitwig window in modules/01-daw-basics/images/01-window-overview.png
WINDOW_AREAS = [
    {"key": "transport", "label": "Transport", "colour": "yellow", "box": (2, 21, 1597, 53),
     "where": "below", "overview_where": (700, 22), "size": 16},
    {"key": "inspector", "label": "Inspector", "colour": "teal", "box": (3, 56, 119, 971)},
    {"key": "tracks", "label": "Track headers", "colour": "green", "box": (123, 82, 265, 778),
     "overview_where": "centre"},
    {"key": "launcher", "label": "Clip Launcher", "colour": "violet", "box": (267, 58, 499, 778),
     "overview_where": "centre"},
    {"key": "arranger", "label": "Arranger", "colour": "orange", "box": (502, 56, 1436, 792),
     "overview_where": "centre"},
    {"key": "browser", "label": "Browser", "colour": "pink", "box": (1440, 56, 1597, 971),
     "overview_where": "centre"},
    {"key": "device", "label": "Device panel", "colour": "blue", "box": (121, 797, 1436, 971),
     "overview_where": "centre"},
    {"key": "footer", "label": "Footer", "colour": "white", "box": (2, 973, 1597, 998),
     "where": "above", "overview_where": (560, 971), "size": 16},
]

JOBS = [
    {
        "dir": ROOT / "modules" / "01-daw-basics" / "images",
        "source": "01-window-overview.png",
        "overview": "11-window-areas.png",
        "single": "12-area-{key}.png",
        "areas": WINDOW_AREAS,
    },
]


def main() -> None:
    for job in JOBS:
        src = Image.open(job["dir"] / job["source"])
        outline_all(src, job["areas"]).save(job["dir"] / job["overview"], optimize=True)
        print("wrote", job["overview"])
        for area in job["areas"]:
            name = job["single"].format(key=area["key"])
            outline_one(src, area["box"], area["label"], area.get("where", "inside")).save(
                job["dir"] / name, optimize=True)
            print("wrote", name)


if __name__ == "__main__":
    main()
