"""Draw outlined areas on captured screenshots.

Takes a raw screenshot from a module's images/ folder and writes copies with one area
outlined (the rest dimmed), or with every area outlined and labelled. Re-run after
re-capturing the source image. It also cuts close-ups out of existing screenshots (CROPS),
so one capture can serve several lessons:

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

M = ROOT / "modules"
EFFECTS = M / "08-effects-and-modulation" / "images"
ARRANGEMENT = M / "06-clips-and-arranging" / "images" / "02-arrangement.png"

# Close-ups: cut `crop` out of `source`, enlarge it `scale` times, add `margin` pixels of
# dark space on top for tags, then outline each area. Area boxes use the source's pixels.
# "at" puts a tag at an (x, y) position in the finished image.
CROPS = [
    {"source": ARRANGEMENT, "out": M / "00-absolute-zero" / "images" / "01-song-tour.png",
     "crop": (0, 0, 1600, 214), "scale": 1, "margin": 0, "areas": [
         {"label": "Drums", "colour": "yellow", "box": (562, 30, 1584, 62), "at": (1310, 32)},
         {"label": "Bass", "colour": "pink", "box": (562, 63, 1584, 95), "at": (1310, 65)},
         {"label": "Chords", "colour": "green", "box": (417, 96, 1438, 128), "at": (1460, 98)},
         {"label": "Melody", "colour": "violet", "box": (1000, 175, 1438, 207), "at": (1460, 177)},
     ]},
    {"source": ARRANGEMENT, "out": M / "06-clips-and-arranging" / "images" / "03-song-sections.png",
     "crop": (398, 0, 1600, 214), "scale": 1.3, "margin": 44, "areas": [
         {"label": "Intro", "colour": "teal", "box": (417, 28, 561, 210), "at": "top"},
         {"label": "Verse", "colour": "green", "box": (564, 28, 853, 210), "at": "top"},
         {"label": "Build", "colour": "yellow", "box": (856, 28, 999, 210), "at": "top"},
         {"label": "Drop", "colour": "orange", "box": (1002, 28, 1291, 210), "at": "top"},
         {"label": "Break", "colour": "violet", "box": (1294, 28, 1437, 210), "at": "top"},
         {"label": "Outro", "colour": "blue", "box": (1440, 28, 1584, 210), "at": "top"},
     ]},
    {"source": M / "06-clips-and-arranging" / "images" / "01-launcher-scenes.png",
     "out": M / "01-daw-basics" / "images" / "14-track-header.png",
     "crop": (0, 39, 202, 83), "scale": 4, "margin": 44, "areas": [
         {"label": "Arm", "colour": "pink", "box": (113, 42, 136, 61), "at": "top"},
         {"label": "Solo", "colour": "yellow", "box": (138, 42, 160, 61), "at": "top"},
         {"label": "Mute", "colour": "teal", "box": (162, 42, 184, 61), "at": "top"},
         {"label": "Volume", "colour": "orange", "box": (32, 62, 160, 81), "at": (150, 170)},
         {"label": "Meter", "colour": "green", "box": (187, 41, 199, 81), "at": (690, 150)},
     ]},
    {"source": M / "01-daw-basics" / "images" / "04-named-track.png",
     "out": EFFECTS / "11-send-knob.png",
     "crop": (3, 756, 119, 972), "scale": 2.5, "margin": 0, "areas": [
         {"label": "Send to FX 1", "colour": "orange", "box": (5, 796, 60, 834), "at": (8, 205)},
     ]},
    {"source": M / "09-mixing-and-export" / "images" / "02-mixer.png",
     "out": M / "09-mixing-and-export" / "images" / "03-peak-limiter.png",
     "crop": (440, 0, 560, 382), "scale": 1.8, "margin": 0, "areas": [
         {"label": "Peak Limiter", "colour": "orange", "box": (473, 74, 556, 92), "at": (58, 180)},
     ]},
] + [
    {"source": EFFECTS / "01-effects-chain.png", "out": EFFECTS / name, "crop": box, "scale": 2.4, "margin": 0, "areas": []}
    for name, box in (
        ("06-eq5.png", (2, 2, 314, 163)),
        ("07-compressor.png", (326, 2, 567, 163)),
        ("08-distortion.png", (579, 2, 799, 163)),
        ("09-delay.png", (810, 2, 1058, 163)),
        ("10-reverb.png", (1069, 2, 1408, 163)),
    )
]


def close_up(job) -> Image.Image:
    x0, y0, x1, y1 = job["crop"]
    k, top = job["scale"], job["margin"]
    part = Image.open(job["source"]).convert("RGB").crop(job["crop"])
    part = part.resize((round((x1 - x0) * k), round((y1 - y0) * k)), Image.LANCZOS)
    out = Image.new("RGB", (part.width, part.height + top), (29, 31, 33))
    out.paste(part, (0, top))
    draw = ImageDraw.Draw(out)
    for area in job["areas"]:
        a, b, c, d = area["box"]
        box = ((a - x0) * k, (b - y0) * k + top, (c - x0) * k, (d - y0) * k + top)
        draw.rectangle(box, outline=COLOURS[area["colour"]], width=3)
        at = area["at"]
        where = (max(0, min(box[0], out.width - 90)), 6) if at == "top" else at
        label(draw, box, area["label"], COLOURS[area["colour"]], size=18, where=where)
    return out


def main() -> None:
    for job in CROPS:
        job["out"].parent.mkdir(parents=True, exist_ok=True)
        close_up(job).save(job["out"], optimize=True)
        print("wrote", job["out"].relative_to(ROOT))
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
