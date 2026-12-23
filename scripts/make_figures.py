#!/usr/bin/env python3
"""Draw the course's diagrams as SVG files.

Every figure is generated from code, so it can be tweaked and redrawn at any time:

    python scripts/make_figures.py          # writes modules/NN-name/figures/*.svg

Lessons link them like any image: ![Alt text](figures/name.svg). The validator checks the
file exists. The look is deliberately close to Bitwig's dark UI: dark panels, orange for
the main sound, teal for a second sound, short "feel" captions instead of numbers.

Standard library only.
"""

from __future__ import annotations

import math
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

BG = "#1d1f21"
PANEL = "#272a2e"
GRID = "#3b4046"
ORANGE = "#ff8a1f"
TEAL = "#2ec4b6"
PINK = "#d65cff"
RED = "#ff5252"
TEXT = "#ececec"
MUTED = "#a3a9b0"
FONT = "Inter, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"

NOTE_NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
WHITE = [0, 2, 4, 5, 7, 9, 11]


# --------------------------------------------------------------------------
# Drawing helpers
# --------------------------------------------------------------------------

class Svg:
    def __init__(self, w: int, h: int, title: str):
        self.w, self.h = w, h
        self.parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{esc(title)}" font-family="{FONT}">',
            f"<title>{esc(title)}</title>",
            f'<rect width="{w}" height="{h}" rx="14" fill="{BG}"/>',
        ]

    def add(self, s: str) -> None:
        self.parts.append(s)

    def rect(self, x, y, w, h, fill, rx=8, stroke=None, sw=1, opacity=None):
        extra = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
        extra += f' opacity="{opacity}"' if opacity is not None else ""
        self.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}"{extra}/>')

    def line(self, x1, y1, x2, y2, color=GRID, sw=1, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{sw}"{d}/>')

    def path(self, pts, color=ORANGE, sw=2.5, fill="none", close=False, opacity=None):
        if not pts:
            return
        d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + (" Z" if close else "")
        op = f' opacity="{opacity}"' if opacity is not None else ""
        self.add(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{sw}" '
                 f'stroke-linejoin="round" stroke-linecap="round"{op}/>')

    def text(self, x, y, s, size=15, color=TEXT, anchor="middle", weight=400, italic=False):
        st = ' font-style="italic"' if italic else ""
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{color}" text-anchor="{anchor}" '
                 f'font-weight="{weight}"{st}>{esc(s)}</text>')

    def circle(self, x, y, r, fill, stroke=None):
        s = f' stroke="{stroke}" stroke-width="2"' if stroke else ""
        self.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}"{s}/>')

    def done(self) -> str:
        return "\n".join(self.parts + ["</svg>", ""])


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def heading(svg: Svg, title: str, sub: str | None = None) -> None:
    svg.text(24, 36, title, 20, TEXT, "start", 700)
    if sub:
        svg.text(24, 60, sub, 14, MUTED, "start")


def plot(svg: Svg, x, y, w, h, fn, color=ORANGE, sw=2.5, n=600, mid_line=True, t0=0.0, t1=1.0):
    """Plot fn(t) for t in [t0, t1]; fn returns -1..1 (clipped to the box)."""
    if mid_line:
        svg.line(x, y + h / 2, x + w, y + h / 2, GRID, 1)
    pts = []
    for i in range(n + 1):
        t = t0 + (t1 - t0) * i / n
        v = max(-1.05, min(1.05, fn(t)))
        pts.append((x + w * i / n, y + h / 2 - v * h / 2))
    svg.path(pts, color, sw)


def panel(svg: Svg, x, y, w, h, label=None, sub=None, color=TEXT):
    svg.rect(x, y, w, h, PANEL, 10)
    if label:
        svg.text(x + w / 2, y + h + 24, label, 16, color, "middle", 700)
    if sub:
        svg.text(x + w / 2, y + h + 44, sub, 14, MUTED, "middle", 400, True)


# Classic shapes, one cycle per unit of t ------------------------------------

def sine(t):
    return math.sin(2 * math.pi * t)


def saw(t):
    return 2 * (t % 1) - 1 if (t % 1) > 1e-9 else 1.0


def square(t):
    return 0.85 if (t % 1) < 0.5 else -0.85


def triangle(t):
    p = t % 1
    return 4 * p - 1 if p < 0.5 else 3 - 4 * p


def saw_harmonics(t, n):
    s = sum(((-1) ** (k + 1)) * math.sin(2 * math.pi * k * t) / k for k in range(1, n + 1))
    return s * 2 / math.pi * 0.9


def hit(t, at, attack=0.004, decay=0.08):
    """Envelope of a single drum-like hit starting at time `at`."""
    if t < at:
        return 0.0
    d = t - at
    return d / attack if d < attack else math.exp(-(d - attack) / decay)


def noise_fn(seed: int):
    rnd = random.Random(seed)
    vals = [rnd.uniform(-1, 1) for _ in range(4001)]
    return lambda t: vals[int((t % 1) * 4000)]


# Keyboard and piano roll ---------------------------------------------------

def keyboard(svg: Svg, x, y, octaves, highlight=None, labels=None, colors=None,
             key_w=34, key_h=130, show_names=True, start_note=0):
    """Draw a piano keyboard starting at C. highlight: semitone indexes (0 = first C)."""
    highlight = set(highlight or [])
    labels = labels or {}
    colors = colors or {}
    n_white = 7 * octaves
    for i in range(n_white):
        semi = 12 * (i // 7) + WHITE[i % 7]
        on = semi in highlight
        fill = colors.get(semi, ORANGE) if on else "#f4f4f4"
        svg.rect(x + i * key_w, y, key_w - 2, key_h, fill, 4, "#111", 1)
        name = NOTE_NAMES[semi % 12]
        if show_names or on:
            svg.text(x + i * key_w + key_w / 2 - 1, y + key_h - 12, name, 13,
                     "#1d1f21", "middle", 700 if on else 400)
        if semi in labels:
            svg.text(x + i * key_w + key_w / 2 - 1, y + key_h + 22, labels[semi], 13, TEXT, "middle", 600)
    bw, bh = key_w * 0.62, key_h * 0.6
    for o in range(octaves):
        for semi_in, after_white in ((1, 0), (3, 1), (6, 3), (8, 4), (10, 5)):
            semi = 12 * o + semi_in
            bx = x + (7 * o + after_white + 1) * key_w - bw / 2 - 1
            on = semi in highlight
            fill = colors.get(semi, ORANGE) if on else "#1a1a1a"
            svg.rect(bx, y, bw, bh, fill, 3, "#000", 1)
            if on:
                svg.text(bx + bw / 2, y + bh - 10, NOTE_NAMES[semi % 12], 11, "#1d1f21", "middle", 700)
            if semi in labels:
                svg.text(bx + bw / 2, y - 10, labels[semi], 13, TEXT, "middle", 600)


def piano_roll(svg: Svg, x, y, w, rows, notes, steps, row_h=22, colors=None, bar=16, label_w=44):
    """rows: note names from top to bottom. notes: (row_name, start_step, length[, color])."""
    h = row_h * len(rows)
    svg.rect(x, y, w, h, PANEL, 6)
    gx, gw = x + label_w, w - label_w
    for i, r in enumerate(rows):
        black = "#" in r
        svg.rect(gx, y + i * row_h, gw, row_h, "#22252a" if black else PANEL, 0)
        svg.line(gx, y + i * row_h, gx + gw, y + i * row_h, GRID, 0.6)
        svg.text(x + label_w - 8, y + i * row_h + row_h * 0.7, r, 12, MUTED, "end")
    for s in range(steps + 1):
        strong = s % bar == 0
        svg.line(gx + gw * s / steps, y, gx + gw * s / steps, y + h,
                 "#59606a" if strong else (GRID if s % 4 == 0 else "#30343a"), 1.4 if strong else 0.6)
    for n in notes:
        r, st, ln = n[0], n[1], n[2]
        col = n[3] if len(n) > 3 else ORANGE
        i = rows.index(r)
        svg.rect(gx + gw * st / steps + 1, y + i * row_h + 2, gw * ln / steps - 2, row_h - 4, col, 3)
    return h


# --------------------------------------------------------------------------
# Module 02: sound fundamentals
# --------------------------------------------------------------------------

def fig_waveshapes(title="Four basic wave shapes"):
    svg = Svg(900, 300, title)
    heading(svg, "Same note, four shapes", "The shape of the wave is the colour of the sound")
    shapes = [(sine, "Sine", "smooth, round, pure"), (triangle, "Triangle", "soft, flute-like"),
              (square, "Square", "hollow, woody, retro"), (saw, "Saw", "buzzy, bright, bold")]
    for i, (fn, name, feel) in enumerate(shapes):
        x = 24 + i * 216
        panel(svg, x, 84, 200, 140, name, feel)
        plot(svg, x + 12, 96, 176, 116, lambda t, f=fn: 0.8 * f(t), t1=2)
    return svg.done()


def fig_loud_quiet():
    svg = Svg(900, 290, "A small wave and a big wave")
    heading(svg, "Bigger swing, bigger sound", "Same pitch, different size: that is volume")
    panel(svg, 24, 84, 410, 140, "Quiet", "gentle, far away")
    plot(svg, 36, 96, 386, 116, lambda t: 0.25 * sine(t), t1=4)
    panel(svg, 466, 84, 410, 140, "Loud", "in your face", ORANGE)
    plot(svg, 478, 96, 386, 116, lambda t: 0.9 * sine(t), t1=4)
    return svg.done()


def fig_low_high():
    svg = Svg(900, 290, "A slow wave and a fast wave")
    heading(svg, "Slow wiggles sound low, fast wiggles sound high",
            "How often the wave repeats is the pitch")
    panel(svg, 24, 84, 410, 140, "Low", "deep, warm, boomy")
    plot(svg, 36, 96, 386, 116, lambda t: 0.8 * sine(t), t1=2)
    panel(svg, 466, 84, 410, 140, "High", "bright, thin, airy")
    plot(svg, 478, 96, 386, 116, lambda t: 0.8 * sine(t), t1=12, color=TEAL, n=900)
    return svg.done()


def fig_clipping():
    svg = Svg(900, 290, "A clean wave and a clipped wave")
    heading(svg, "Hitting the ceiling", "Push past the top and the peaks get chopped flat")
    panel(svg, 24, 84, 410, 140, "Clean", "round and clear")
    plot(svg, 36, 96, 386, 116, lambda t: 0.75 * sine(t), t1=3)
    panel(svg, 466, 84, 410, 140, "Clipped", "harsh, crackly", RED)
    svg.line(478, 96 + 116 * 0.2, 864, 96 + 116 * 0.2, RED, 1.2, "6 5")
    svg.line(478, 96 + 116 * 0.8, 864, 96 + 116 * 0.8, RED, 1.2, "6 5")
    plot(svg, 478, 96, 386, 116, lambda t: max(-0.6, min(0.6, 1.3 * sine(t))), t1=3)
    return svg.done()


def fig_harmonics():
    svg = Svg(900, 300, "A pure tone and a rich tone")
    heading(svg, "Pure tone vs rich tone", "Extra quiet high tones (harmonics) stack on top of the note")
    panel(svg, 24, 84, 270, 140, "Just the note", "plain, like a whistle")
    plot(svg, 36, 96, 246, 116, lambda t: 0.8 * sine(t), t1=2)
    panel(svg, 315, 84, 270, 140, "+ a few harmonics", "warmer, more body")
    plot(svg, 327, 96, 246, 116, lambda t: saw_harmonics(t, 3), t1=2)
    panel(svg, 606, 84, 270, 140, "+ lots of harmonics", "bright, buzzy, rich", ORANGE)
    plot(svg, 618, 96, 246, 116, lambda t: saw_harmonics(t, 30), t1=2, n=900)
    return svg.done()


# --------------------------------------------------------------------------
# Module 03: rhythm and drums
# --------------------------------------------------------------------------

def fig_drum_anatomy():
    svg = Svg(900, 300, "The front and the tail of a drum hit")
    heading(svg, "Every drum hit has a front and a tail",
            "The front gives it snap, the tail gives it boom or ring")
    panel(svg, 24, 84, 852, 150)
    carrier = noise_fn(3)
    env = lambda t: hit(t, 0.08, 0.006, 0.12)
    plot(svg, 40, 96, 820, 126, lambda t: 0.95 * env(t) * (0.55 * sine(t * 9) + 0.45 * carrier(t)),
         n=1400, sw=1.4)
    svg.rect(40 + 820 * 0.07, 90, 820 * 0.05, 140, PINK, 4, opacity=0.18)
    svg.rect(40 + 820 * 0.13, 90, 820 * 0.5, 140, TEAL, 4, opacity=0.12)
    svg.text(40 + 820 * 0.095, 262, "front: snap, click", 14, PINK, "middle", 700)
    svg.text(40 + 820 * 0.38, 262, "tail: boom, body, ring", 14, TEAL, "middle", 700)
    return svg.done()


# --------------------------------------------------------------------------
# Module 04: notes, scales and chords
# --------------------------------------------------------------------------

def fig_keyboard_octave():
    svg = Svg(900, 270, "One octave of a piano keyboard with note names")
    heading(svg, "Twelve notes, then it starts again",
            "White keys have letter names; black keys sit between them")
    keyboard(svg, 214, 84, 2, labels={1: "C# (or Db)"}, key_w=34)
    svg.text(214 + 7 * 34, 250, "the next C sounds like the same note, higher: one octave up", 13, MUTED)
    return svg.done()


def fig_scale(name, notes, steps_text, title, feel, color=ORANGE):
    svg = Svg(900, 290, title)
    heading(svg, title, feel)
    hl = set(notes)
    keyboard(svg, 214, 84, 2, highlight=hl, colors={n: color for n in hl})
    if steps_text:
        for i, (a, b) in enumerate(zip(notes, notes[1:])):
            xa = key_center(214, a, 34)
            xb = key_center(214, b, 34)
            svg.text((xa + xb) / 2, 258, steps_text[i], 13, MUTED, "middle", 700)
    return svg.done()


def key_center(x0, semi, key_w):
    o, s = divmod(semi, 12)
    if s in WHITE:
        return x0 + (7 * o + WHITE.index(s)) * key_w + key_w / 2 - 1
    after = {1: 0, 3: 1, 6: 3, 8: 4, 10: 5}[s]
    return x0 + (7 * o + after + 1) * key_w - 1


def fig_triads():
    svg = Svg(900, 300, "C major and A minor chords on the keyboard")
    heading(svg, "Stack every other white key and you get a chord",
            "Root, third, fifth: the third decides happy or sad")
    keyboard(svg, 24, 84, 2, highlight={0, 4, 7}, labels={0: "root", 4: "3rd", 7: "5th"}, key_w=29, key_h=120)
    svg.text(24 + 7 * 29, 270, "C major: bright, happy, settled", 15, ORANGE, "middle", 700)
    keyboard(svg, 470, 84, 2, highlight={9, 12, 16}, colors={9: TEAL, 12: TEAL, 16: TEAL},
             labels={9: "root", 12: "3rd", 16: "5th"}, key_w=29, key_h=120)
    svg.text(470 + 7 * 29, 270, "A minor: soft, sad, moody", 15, TEAL, "middle", 700)
    return svg.done()


def fig_progression_pop():
    svg = Svg(900, 330, "The four-chord pop progression C, G, A minor, F")
    heading(svg, "Four chords you have heard a thousand times",
            "C - G - Am - F: home, lift, ache, open")
    chords = [("C", "I", "home", {0, 4, 7}, ORANGE), ("G", "V", "lift", {7, 11, 14}, ORANGE),
              ("Am", "vi", "ache", {9, 12, 16}, TEAL), ("F", "IV", "open", {5, 9, 12}, ORANGE)]
    for i, (name, num, feel, notes, col) in enumerate(chords):
        x = 24 + i * 216
        keyboard(svg, x + 6, 84, 2, highlight=notes, colors={n: col for n in notes},
                 key_w=13.5, key_h=110, show_names=False)
        svg.text(x + 100, 230, name, 24, col, "middle", 800)
        svg.text(x + 100, 256, num, 15, MUTED, "middle", 700)
        svg.text(x + 100, 282, feel, 15, TEXT, "middle", 400, True)
    return svg.done()


def fig_consonance():
    svg = Svg(900, 330, "Two notes that blend and two notes that rub")
    heading(svg, "Blend vs rub", "Play two notes together and their waves add up")
    panel(svg, 24, 84, 852, 80, "C + G (a fifth): smooth, steady, strong", None, ORANGE)
    plot(svg, 36, 90, 828, 68, lambda t: 0.48 * (sine(t * 20) + sine(t * 30)), n=2400, sw=1.6)
    panel(svg, 24, 206, 852, 80, "C + C# (a half step): wobbly, tense, crunchy", None, RED)
    plot(svg, 36, 212, 828, 68, lambda t: 0.48 * (sine(t * 30) + sine(t * 33)), n=2400, sw=1.6, color=RED)
    return svg.done()


def fig_tension_meter():
    svg = Svg(900, 250, "Intervals from smooth to tense")
    heading(svg, "From sweet to spicy", "Two notes played together, ranked by how much they rub")
    x0, x1, y = 40, 860, 110
    steps = 40
    for i in range(steps):
        t = i / (steps - 1)
        r = int(46 + t * (255 - 46))
        g = int(196 + t * (82 - 196))
        b = int(182 + t * (82 - 182))
        svg.rect(x0 + (x1 - x0) * i / steps, y, (x1 - x0) / steps + 1, 26, f"#{r:02x}{g:02x}{b:02x}", 0)
    items = [("octave", 0.02), ("5th", 0.12), ("4th", 0.22), ("major 3rd", 0.33), ("minor 3rd", 0.43),
             ("6th", 0.52), ("minor 7th", 0.66), ("2nd", 0.76), ("tritone", 0.87), ("half step", 0.98)]
    for i, (name, pos) in enumerate(items):
        x = x0 + (x1 - x0) * pos
        svg.line(x, y + 26, x, y + 42 + (i % 2) * 22, MUTED, 1)
        svg.text(x, y + 58 + (i % 2) * 22, name, 13, TEXT, "middle", 600)
    svg.text(x0, y - 12, "sweet, open, resolved", 14, TEAL, "start", 700)
    svg.text(x1, y - 12, "spicy, tense, wants to move", 14, RED, "end", 700)
    return svg.done()


def fig_sus_resolve():
    svg = Svg(900, 300, "A suspended chord resolving to a major chord")
    heading(svg, "Tension, then release", "Csus4 holds an F that leans on the E. Let it fall and the chord sighs home")
    rows = ["G", "F", "E", "D", "C"]
    notes = [("G", 0, 16), ("F", 0, 16, PINK), ("C", 0, 16),
             ("G", 16, 16), ("E", 16, 16, TEAL), ("C", 16, 16)]
    piano_roll(svg, 120, 84, 660, rows, notes, 32, row_h=28)
    svg.text(120 + 44 + 616 * 0.25, 250, "Csus4: hanging, unfinished", 15, PINK, "middle", 700)
    svg.text(120 + 44 + 616 * 0.75, 250, "C: landed, relaxed", 15, TEAL, "middle", 700)
    return svg.done()


def fig_melody_qa():
    svg = Svg(900, 330, "A two-bar melody: a question and an answer")
    heading(svg, "Question and answer", "Bar 1 ends up in the air; bar 2 comes back home to A")
    rows = ["E5", "D5", "C5", "B4", "A4", "G4", "E4"]
    q = [("A4", 0, 2), ("C5", 2, 2), ("E5", 4, 4), ("D5", 8, 2), ("C5", 10, 2), ("D5", 12, 4, PINK)]
    a = [("A4", 16, 2), ("C5", 18, 2), ("B4", 20, 4), ("G4", 24, 2), ("B4", 26, 2), ("A4", 28, 4, TEAL)]
    piano_roll(svg, 90, 84, 720, rows, q + a, 32, row_h=24)
    svg.text(90 + 44 + 676 * 0.25, 280, "question: ends on D, feels open", 15, PINK, "middle", 700)
    svg.text(90 + 44 + 676 * 0.75, 280, "answer: ends on A, feels finished", 15, TEAL, "middle", 700)
    return svg.done()


def fig_steps_leaps():
    svg = Svg(900, 330, "A melody that moves by steps and one that leaps")
    heading(svg, "Steps sing, leaps shout", "Mostly steps with the odd leap is the classic recipe")
    rows = ["A5", "G5", "E5", "D5", "C5", "A4", "G4", "E4"]
    steps = [("C5", 0, 2), ("D5", 2, 2), ("E5", 4, 2), ("D5", 6, 2), ("C5", 8, 2), ("A4", 10, 2), ("C5", 12, 4)]
    leaps = [("A4", 16, 2, TEAL), ("A5", 18, 4, TEAL), ("G5", 22, 2, TEAL), ("E5", 24, 2, TEAL),
             ("C5", 26, 2, TEAL), ("A4", 28, 4, TEAL)]
    piano_roll(svg, 90, 84, 720, rows, steps + leaps, 32, row_h=24)
    svg.text(90 + 44 + 676 * 0.25, 300, "steps: smooth, easy to hum", 15, ORANGE, "middle", 700)
    svg.text(90 + 44 + 676 * 0.75, 300, "a leap: drama, a big moment", 15, TEAL, "middle", 700)
    return svg.done()


# --------------------------------------------------------------------------
# Module 05: synthesis
# --------------------------------------------------------------------------

def fig_filter():
    svg = Svg(900, 300, "A saw wave before and after a low-pass filter")
    heading(svg, "A low-pass filter sands off the edges",
            "Close the cutoff and the bright top end melts away")
    panel(svg, 24, 84, 270, 140, "Filter open", "bright, buzzy, sharp", ORANGE)
    plot(svg, 36, 96, 246, 116, lambda t: saw_harmonics(t, 30), t1=2, n=900)
    panel(svg, 315, 84, 270, 140, "Half closed", "warm, rounded")
    plot(svg, 327, 96, 246, 116, lambda t: saw_harmonics(t, 4), t1=2, color=PINK)
    panel(svg, 606, 84, 270, 140, "Nearly closed", "dark, muffled, deep", TEAL)
    plot(svg, 618, 96, 246, 116, lambda t: saw_harmonics(t, 1), t1=2, color=TEAL)
    return svg.done()


def adsr_points(x, y, w, h, a, d, s, hold, r):
    tot = a + d + hold + r
    k = w / tot
    return [(x, y + h), (x + a * k, y), (x + (a + d) * k, y + h * (1 - s)),
            (x + (a + d + hold) * k, y + h * (1 - s)), (x + w, y + h)]


def fig_adsr():
    svg = Svg(900, 340, "An ADSR envelope and two example shapes")
    heading(svg, "Attack, Decay, Sustain, Release", "How a note fades in, settles and dies away")
    panel(svg, 24, 84, 460, 180)
    pts = adsr_points(44, 100, 420, 140, 1, 1.2, 0.6, 2, 1.6)
    svg.path(pts, ORANGE, 3)
    labels = [("A", (pts[0][0] + pts[1][0]) / 2), ("D", (pts[1][0] + pts[2][0]) / 2),
              ("S", (pts[2][0] + pts[3][0]) / 2), ("R", (pts[3][0] + pts[4][0]) / 2)]
    for name, lx in labels:
        svg.text(lx, 258, name, 18, ORANGE, "middle", 800)
    svg.text(254, 300, "key down ... key held ... key up", 14, MUTED, "middle", 400, True)
    panel(svg, 510, 84, 170, 180, "Pluck", "A 0, short D, S 0", TEAL)
    svg.path(adsr_points(522, 104, 146, 140, 0.05, 0.9, 0.0, 0.2, 0.4), TEAL, 3)
    panel(svg, 706, 84, 170, 180, "Pad", "slow A, high S, long R", PINK)
    svg.path(adsr_points(718, 104, 146, 140, 2.2, 0.8, 0.85, 1.2, 2.4), PINK, 3)
    return svg.done()


def fig_lfo():
    svg = Svg(900, 300, "A slow LFO moving the volume of a note")
    heading(svg, "An LFO is an invisible hand on a knob",
            "Here a slow wave moves the volume up and down: a pulsing, breathing note")
    panel(svg, 24, 84, 852, 150)
    lfo = lambda t: 0.55 + 0.4 * math.sin(2 * math.pi * t * 4)
    plot(svg, 40, 96, 820, 126, lambda t: lfo(t) * sine(t * 70), n=3000, sw=1.2)
    plot(svg, 40, 96, 820, 126, lambda t: lfo(t), color=TEAL, sw=2.5, mid_line=False)
    svg.text(450, 262, "teal: the LFO   orange: what you hear", 14, MUTED, "middle")
    return svg.done()


def fig_unison():
    svg = Svg(900, 290, "One saw voice and three slightly detuned voices")
    heading(svg, "Detune makes it fat", "Stack copies a hair out of tune and they shimmer against each other")
    panel(svg, 24, 84, 410, 140, "One voice", "clean, narrow")
    plot(svg, 36, 96, 386, 116, lambda t: 0.8 * saw_harmonics(t, 20), t1=3, n=900)
    panel(svg, 466, 84, 410, 140, "Three detuned voices", "wide, lush, chorusy", ORANGE)
    plot(svg, 478, 96, 386, 116,
         lambda t: 0.32 * (saw_harmonics(t, 20) + saw_harmonics(t * 1.03, 20) + saw_harmonics(t * 0.97 + .2, 20)),
         t1=3, n=900)
    return svg.done()


def fig_sound_roles():
    svg = Svg(900, 380, "Three jobs in a track: low, middle and top")
    heading(svg, "Every sound has a job", "Pick one sound for each lane, and make neighbours different: long next to short, dark next to bright")
    x, w, lane_h = 150, 710, 80
    lanes = [("top", "sparkle and hooks", ["lead", "hats", "pluck", "bell"], TEAL),
             ("middle", "harmony and colour", ["chords", "pad", "keys", "snare"], ORANGE),
             ("bottom", "weight and groove", ["bass", "kick", "sub"], PINK)]
    for i, (name, feel, parts, col) in enumerate(lanes):
        y = 86 + i * (lane_h + 10)
        svg.rect(x, y, w, lane_h, PANEL, 8)
        svg.rect(x, y, 6, lane_h, col, 3)
        svg.text(x - 14, y + 36, name, 17, TEXT, "end", 800)
        svg.text(x - 14, y + 56, feel, 11, MUTED, "end", 400, True)
        for j, part in enumerate(parts):
            px = x + 40 + j * 165
            svg.rect(px, y + 22, 130, 36, col, 18, opacity=0.85)
            svg.text(px + 65, y + 46, part, 15, "#1d1f21", "middle", 800)
    return svg.done()


# --------------------------------------------------------------------------
# Module 06: arranging
# --------------------------------------------------------------------------

def fig_energy_curve():
    svg = Svg(900, 330, "Energy over a typical dance track arrangement")
    heading(svg, "A track is a journey, not a loop",
            "Each section adds or takes away parts so the energy rises and falls")
    sections = [("Intro", 8, 0.25), ("Verse", 16, 0.45), ("Build", 8, 0.7), ("Drop", 16, 1.0),
                ("Break", 8, 0.35), ("Build", 8, 0.75), ("Drop", 16, 1.0), ("Outro", 8, 0.3)]
    total = sum(s[1] for s in sections)
    x, y0, w, h = 40, 96, 820, 160
    svg.rect(x, y0, w, h, PANEL, 8)
    cx = x
    for i, (name, bars, e) in enumerate(sections):
        sw = w * bars / total
        col = ORANGE if e >= 0.95 else (PINK if "Build" in name else TEAL)
        svg.rect(cx + 2, y0 + h - h * e * 0.9, sw - 4, h * e * 0.9, col, 4, opacity=0.85)
        svg.text(cx + sw / 2, y0 + h + 24, name, 14, TEXT, "middle", 700)
        svg.text(cx + sw / 2, y0 + h + 44, f"{bars} bars", 12, MUTED, "middle")
        cx += sw
    return svg.done()


def fig_workflow():
    svg = Svg(900, 330, "A typical producer workflow in six stages")
    heading(svg, "How most tracks get made", "Move fast on the left, slow down on the right. Do not mix while you are still writing")
    stages = [("set up", "tracks and sounds", "5 min", TEAL), ("loop", "best 8 bars", "1 session", ORANGE),
              ("arrange", "copy, then take away", "1 session", ORANGE), ("details", "fills, sweeps, chops", "1 session", PINK),
              ("mix", "fresh ears", "next day", "#8f86ff"), ("export", "and listen away", "15 min", TEAL)]
    x0, y, w, h, gap = 30, 110, 128, 120, 12
    for i, (name, sub, when, col) in enumerate(stages):
        x = x0 + i * (w + gap)
        svg.rect(x, y, w, h, PANEL, 10)
        svg.rect(x, y, w, 8, col, 4)
        svg.text(x + w / 2, y + 48, name, 18, TEXT, "middle", 800)
        svg.text(x + w / 2, y + 72, sub, 12, MUTED, "middle", 400, True)
        svg.text(x + w / 2, y + 100, when, 12, col, "middle", 700)
        if i < len(stages) - 1:
            ax = x + w + 1
            svg.path([(ax, y + h / 2 - 6), (ax + gap - 2, y + h / 2), (ax, y + h / 2 + 6)], MUTED, 2)
    svg.text(x0, y + h + 44, "creative: quick and messy", 13, ORANGE, "start", 700)
    svg.text(x0 + 6 * (w + gap) - gap, y + h + 44, "technical: careful and calm", 13, "#8f86ff", "end", 700)
    return svg.done()


# --------------------------------------------------------------------------
# Module 07: audio and sampling
# --------------------------------------------------------------------------

def vocal_like(t):
    env = 0.0
    for start, length in ((0.04, 0.24), (0.36, 0.18), (0.6, 0.3)):
        if start <= t <= start + length:
            p = (t - start) / length
            env = max(env, max(0.0, math.sin(math.pi * p)) ** 0.6)
    return env * (0.6 * sine(t * 120) + 0.3 * sine(t * 241) + 0.1 * sine(t * 362))


def fig_slices():
    svg = Svg(900, 300, "A recorded vocal cut into chops")
    heading(svg, "One take, many chops", "Cut at the start of each sound; every piece becomes a new instrument")
    panel(svg, 24, 84, 852, 150)
    plot(svg, 40, 96, 820, 126, vocal_like, n=4000, sw=1)
    for i, cut in enumerate((0.03, 0.2, 0.35, 0.59, 0.76)):
        x = 40 + 820 * cut
        svg.line(x, 90, x, 230, PINK, 2, "5 4")
        svg.text(x + 18, 108, str(i + 1), 14, PINK, "middle", 800)
    svg.text(450, 262, "ooh ... ah ... mm: each dashed line is a cut", 14, MUTED, "middle")
    return svg.done()


def fig_repitch():
    svg = Svg(900, 330, "The same chop played at three pitches")
    heading(svg, "Higher key, faster and shorter",
            "Sampler's Repitch mode works like a tape: speed and pitch move together")
    rows = [("C4: one octave up", 0.5, "chipmunk, quick", TEAL), ("C3: as recorded", 1.0, "natural", ORANGE),
            ("C2: one octave down", 2.0, "deep, slow, monster", PINK)]
    for i, (label, scale, feel, col) in enumerate(rows):
        y = 84 + i * 76
        svg.rect(250, y, 626, 60, PANEL, 8)
        svg.text(236, y + 28, label, 14, col, "end", 700)
        svg.text(236, y + 47, feel, 13, MUTED, "end", 400, True)
        length = 0.25 * scale
        fn = lambda t, L=length: (max(0.0, math.sin(math.pi * min(1, t / L))) ** 0.6 if t < L else 0) * \
            sine(t / (L / 0.25) * 60)
        plot(svg, 260, y + 4, 606, 52, fn, color=col, n=2400, sw=1.2, t1=0.55)
    return svg.done()


def fig_fades():
    svg = Svg(900, 290, "A chop with a click and a chop with short fades")
    heading(svg, "Little fades stop the clicks", "Cutting in the middle of a wave makes a pop; a tiny fade smooths it")
    panel(svg, 24, 84, 410, 140, "No fade", "click! at the edges", RED)
    plot(svg, 36, 96, 386, 116, lambda t: 0.8 * sine(t * 6 + 0.25) if 0.1 < t < 0.9 else 0, n=900)
    svg.circle(36 + 386 * 0.1, 96 + 58, 9, "none", RED)
    svg.circle(36 + 386 * 0.9, 96 + 58, 9, "none", RED)
    panel(svg, 466, 84, 410, 140, "Short fades", "clean in, clean out", TEAL)
    fade = lambda t: 0 if not 0.1 < t < 0.9 else min(1, (t - 0.1) / 0.06, (0.9 - t) / 0.06)
    plot(svg, 478, 96, 386, 116, lambda t: 0.8 * fade(t) * sine(t * 6 + 0.25), n=900, color=TEAL)
    return svg.done()


# --------------------------------------------------------------------------
# Module 08: effects
# --------------------------------------------------------------------------

def drum_loop(t):
    carrier = 0.6 * sine(t * 180) + 0.4 * NOISE8(t)
    peaks = (0.95, 0.45, 0.8, 0.35, 1.0, 0.5, 0.85, 0.4)
    env = sum(p * hit(t, i / 8 + 0.01, 0.003, 0.03) for i, p in enumerate(peaks))
    return env * carrier


NOISE8 = noise_fn(8)


def fig_compression():
    svg = Svg(900, 330, "A drum loop before and after compression")
    heading(svg, "Compression evens things out",
            "Loud hits get pushed down, then everything is turned back up: punchier, denser")
    panel(svg, 24, 84, 410, 150, "Before", "spiky: some hits jump out", MUTED)
    plot(svg, 36, 96, 386, 126, drum_loop, n=3000, sw=1)
    th = 0.45
    svg.line(36, 96 + 63 * (1 - th), 422, 96 + 63 * (1 - th), PINK, 1.2, "6 5")
    svg.text(420, 96 + 63 * (1 - th) - 6, "threshold", 12, PINK, "end")

    def comp(t):
        v = drum_loop(t)
        a = abs(v)
        if a > th:
            a = th + (a - th) / 4
        return math.copysign(a, v) * 1.6

    panel(svg, 466, 84, 410, 150, "After", "even, solid, punchy", ORANGE)
    plot(svg, 478, 96, 386, 126, comp, n=3000, sw=1)
    return svg.done()


def fig_reverb_delay():
    svg = Svg(900, 300, "A dry hit, the same hit with reverb, and with delay")
    heading(svg, "Space: reverb blurs, delay repeats", "Both add a tail after the sound; they just shape it differently")
    nz = noise_fn(5)
    panel(svg, 24, 84, 270, 140, "Dry", "close, tight, upfront")
    plot(svg, 36, 96, 246, 116, lambda t: hit(t, 0.05, 0.004, 0.04) * nz(t), n=1200, sw=1)
    panel(svg, 315, 84, 270, 140, "Reverb", "a room or a hall", TEAL)
    plot(svg, 327, 96, 246, 116,
         lambda t: (hit(t, 0.05, 0.004, 0.04) + 0.45 * hit(t, 0.07, 0.05, 0.35)) * nz(t), n=1200, sw=1,
         color=TEAL)
    panel(svg, 606, 84, 270, 140, "Delay", "echo, echo, echo", PINK)
    plot(svg, 618, 96, 246, 116,
         lambda t: sum((0.55 ** k) * hit(t, 0.05 + 0.22 * k, 0.004, 0.04) for k in range(5)) * nz(t),
         n=1200, sw=1, color=PINK)
    return svg.done()


def fig_distortion():
    svg = Svg(900, 300, "A clean wave, soft distortion, hard distortion and bit crushing")
    heading(svg, "Four flavours of dirt", "Squash the wave's shape and new, gritty harmonics appear")
    shapes = [
        ("Clean", "pure", lambda t: 0.8 * sine(t), MUTED),
        ("Soft clip", "warm, thick", lambda t: math.tanh(3 * sine(t)) / math.tanh(3) * 0.8, ORANGE),
        ("Hard clip", "fuzzy, aggressive", lambda t: max(-0.55, min(0.55, 2 * sine(t))) / 0.55 * 0.8, RED),
        ("Bit crush", "lo-fi, gritty, retro", lambda t: round(sine(t) * 3) / 3 * 0.8, PINK),
    ]
    for i, (name, feel, fn, col) in enumerate(shapes):
        x = 24 + i * 216
        panel(svg, x, 84, 200, 140, name, feel, col)
        plot(svg, x + 12, 96, 176, 116, fn, t1=2, color=col if col != MUTED else ORANGE, n=800)
    return svg.done()


def fig_eq_map():
    svg = Svg(900, 320, "A map of the frequency range with feel words")
    heading(svg, "The EQ map: where the feelings live",
            "Left is low, right is high. Boost to bring a feeling out, cut to calm it down")
    x, y, w, h = 40, 90, 820, 150
    svg.rect(x, y, w, h, PANEL, 8)
    zones = [("sub", "felt more than heard", 0.0, 0.1, "#5b4bff"), ("boom", "kick and bass weight", 0.1, 0.24, PINK),
             ("mud", "boxy when too much", 0.24, 0.42, "#8d7b68"), ("body", "warmth of voices, keys", 0.42, 0.56, ORANGE),
             ("bite", "snap, presence, edge", 0.56, 0.78, RED), ("air", "sparkle, shimmer", 0.78, 1.0, TEAL)]
    for name, feel, a, b, col in zones:
        svg.rect(x + w * a + 2, y + 6, w * (b - a) - 4, h - 12, col, 6, opacity=0.25)
        svg.text(x + w * (a + b) / 2, y + 40, name, 18, TEXT, "middle", 800)
        svg.text(x + w * (a + b) / 2, y + h + 24, feel, 12, MUTED, "middle", 400, True)
    svg.text(x, y + h + 56, "low", 13, MUTED, "start", 700)
    svg.text(x + w, y + h + 56, "high", 13, MUTED, "end", 700)
    return svg.done()


def fig_sidechain():
    svg = Svg(900, 320, "A bass ducking under each kick")
    heading(svg, "Sidechain pump", "Each kick pushes the bass down for a moment, then it swells back: room for the kick, plus groove")
    x, w = 40, 820
    svg.rect(x, 84, w, 60, PANEL, 8)
    svg.text(x + w - 10, 104, "kick", 13, MUTED, "end", 700)
    for i in range(4):
        svg.rect(x + w * i / 4 + 6, 94, 18, 40, ORANGE, 3)
    svg.rect(x, 160, w, 110, PANEL, 8)
    svg.text(x + w - 10, 180, "bass volume", 13, MUTED, "end", 700)

    def duck(t):
        p = (t * 4) % 1
        return 1 - 0.85 * math.exp(-p / 0.12)

    plot(svg, x, 170, w, 96, lambda t: duck(t) * 0.8 * sine(t * 60), n=3000, sw=1.2, color=TEAL)
    plot(svg, x, 170, w, 96, lambda t: duck(t) * 0.8, n=600, sw=2.5, color=PINK, mid_line=False)
    return svg.done()


# --------------------------------------------------------------------------
# Module 09: mixing
# --------------------------------------------------------------------------

def fig_mix_stage():
    svg = Svg(900, 400, "A map of where each part sits in a mix")
    heading(svg, "Give every part its own spot", "Left to right is panning; bottom to top is low to high")
    x, y, w, h = 120, 84, 660, 270
    svg.rect(x, y, w, h, PANEL, 10)
    svg.line(x + w / 2, y + 8, x + w / 2, y + h - 8, GRID, 1, "4 6")
    svg.text(x - 10, y + 20, "high", 13, MUTED, "end", 700)
    svg.text(x - 10, y + h - 8, "low", 13, MUTED, "end", 700)
    svg.text(x + 8, y + h + 22, "left", 13, MUTED, "start", 700)
    svg.text(x + w / 2, y + h + 22, "centre", 13, MUTED, "middle", 700)
    svg.text(x + w - 8, y + h + 22, "right", 13, MUTED, "end", 700)
    parts = [("kick", 0.5, 0.88, ORANGE, 26), ("bass", 0.5, 0.68, ORANGE, 26), ("snare", 0.5, 0.48, ORANGE, 22),
             ("lead", 0.5, 0.28, PINK, 22), ("hats", 0.68, 0.14, TEAL, 20), ("shaker", 0.3, 0.18, TEAL, 18),
             ("pad L", 0.14, 0.45, "#8f86ff", 22), ("pad R", 0.86, 0.45, "#8f86ff", 22),
             ("keys", 0.33, 0.5, TEAL, 22), ("chops", 0.72, 0.36, PINK, 20)]
    for name, px, py, col, r in parts:
        svg.circle(x + w * px, y + h * py, r, col)
        svg.text(x + w * px, y + h * py + 5, name, 12, "#1d1f21", "middle", 800)
    return svg.done()


def fig_eq_carve():
    svg = Svg(900, 300, "Kick and bass overlapping, then carved apart with EQ")
    heading(svg, "Carve a pocket", "Two sounds fighting for the same spot get muddy. A small cut in one makes room for the other")

    def bump(c, wdt):
        return lambda t: math.exp(-((t - c) / wdt) ** 2)

    for i, (title, cut, feel, col) in enumerate((("Fighting", 0.0, "muddy, flabby low end", RED),
                                                  ("Carved", 0.55, "tight kick, clear bass", TEAL))):
        x = 24 + i * 442
        panel(svg, x, 84, 410, 140, title, feel, col)
        k = bump(0.3, 0.12)
        b = bump(0.42, 0.18)
        dip = bump(0.3, 0.07)
        plot(svg, x + 12, 96, 386, 116, lambda t, k=k: 1.6 * k(t) - 0.85, color=ORANGE, mid_line=False)
        plot(svg, x + 12, 96, 386, 116, lambda t, b=b, c=cut, d=dip: 1.6 * b(t) * (1 - c * d(t)) - 0.85,
             color=PINK, mid_line=False)
        svg.text(x + 20, 112, "kick", 13, ORANGE, "start", 700)
        svg.text(x + 20, 130, "bass", 13, PINK, "start", 700)
    return svg.done()


def fig_headroom():
    svg = Svg(900, 300, "Three master meters: too quiet, healthy and clipping")
    heading(svg, "Where your master meter should live", "Loud enough to feel, with a little room under the ceiling")
    meters = [("Too quiet", 0.35, "weak, lifeless", MUTED), ("Healthy", 0.82, "full, with headroom", TEAL),
              ("Clipping", 1.0, "harsh, distorted", RED)]
    for i, (name, lvl, feel, col) in enumerate(meters):
        x = 150 + i * 220
        svg.rect(x, 84, 60, 160, PANEL, 6)
        svg.rect(x + 8, 84 + 160 * (1 - lvl) + 4, 44, 160 * lvl - 8, col, 4)
        svg.line(x - 8, 88, x + 68, 88, RED, 1.4, "4 4")
        svg.text(x + 30, 270, name, 15, col if col != MUTED else TEXT, "middle", 700)
        svg.text(x + 30, 290, feel, 13, MUTED, "middle", 400, True)
    svg.text(140, 92, "ceiling", 12, RED, "end", 700)
    return svg.done()


# --------------------------------------------------------------------------

# --------------------------------------------------------------------------
# Course track: one song built across modules 01 to 09
# --------------------------------------------------------------------------

def fig_course_track_plan():
    svg = Svg(900, 420, "Your course track: eight track slots and the module that fills each one")
    heading(svg, "Your course track: one song, eight slots",
            "8-Track gives you eight instrument and audio tracks. Here is who moves in, and when")
    slots = [("Drums", "instrument", "module 03", ORANGE), ("Bass", "instrument", "module 04", PINK),
             ("Chords", "instrument", "module 04", TEAL), ("Melody", "instrument", "module 04", TEAL),
             ("Pad", "instrument", "module 05", TEAL), ("Vocal chop", "audio or Sampler", "module 07", ORANGE),
             ("Ear candy", "audio", "module 07", PINK), ("Spare", "your idea", "any time", MUTED)]
    for i, (name, kind, when, col) in enumerate(slots):
        y = 84 + i * 39
        svg.rect(40, y, 820, 33, PANEL, 6)
        svg.rect(40, y, 6, 33, col, 3)
        svg.text(66, y + 22, str(i + 1), 14, MUTED, "start", 700)
        svg.text(96, y + 22, name, 16, TEXT, "start", 800)
        svg.text(330, y + 22, kind, 13, MUTED, "start", 400, True)
        svg.rect(700, y + 6, 140, 21, col, 10, opacity=0.85)
        svg.text(770, y + 21, when, 12, "#1d1f21", "middle", 800)
    return svg.done()


def song_plan(title, rows, sub):
    """Lanes over 65 bars. rows: (track, colour, [(first bar, bar after the last), ...])."""
    x0, w, top, lane = 130, 740, 112, 38
    svg = Svg(900, top + lane * len(rows) + 48, title)
    heading(svg, title, sub)
    bar = lambda b: x0 + w * (b - 1) / 65
    sections = [("Intro", 1, 9), ("Verse", 9, 25), ("Build", 25, 33), ("Drop", 33, 49),
                ("Breakdown", 49, 57), ("Outro", 57, 65)]
    bottom = top + lane * len(rows)
    for name, a, b in sections:
        svg.text((bar(a) + bar(b)) / 2, top - 14, name, 14, TEXT, "middle", 700)
    for i, (name, col, blocks) in enumerate(rows):
        y = top + i * lane
        svg.rect(x0, y + 2, w, lane - 6, PANEL, 4)
        svg.text(x0 - 14, y + 23, name, 15, TEXT, "end", 700)
        for a, b in blocks:
            svg.rect(bar(a) + 1, y + 4, bar(b) - bar(a) - 2, lane - 10, col, 4, opacity=0.9)
    for b in (1, 9, 25, 33, 49, 57, 65):
        svg.line(bar(b), top - 4, bar(b), bottom + 6, GRID, 1.5)
        svg.text(bar(b), bottom + 24, str(b), 13, MUTED)
    return svg.done()


SONG_ROWS = [("Drums", ORANGE, [(9, 32), (32, 33), (33, 49), (57, 65)]),
             ("Bass", PINK, [(9, 25), (33, 49), (57, 65)]),
             ("Chords", TEAL, [(9, 49)]),
             ("Melody", "#8f86ff", [(33, 57)]),
             ("Pad", TEAL, [(1, 9), (25, 57), (65, 66)])]

AUDIO_ROWS = [("Vocal Chop", ORANGE, [(17, 25), (57, 65)]),
              ("Ear Candy", PINK, [(9, 10), (32, 33), (33, 34), (49.75, 50.25), (51.75, 52.25),
                                   (53.75, 54.25), (55.75, 56.25)])]


FIGURES = {
    "01-daw-basics": {
        "course-track-plan": fig_course_track_plan,
    },
    "02-sound-fundamentals": {
        "waveshapes": fig_waveshapes,
        "loud-quiet": fig_loud_quiet,
        "low-high": fig_low_high,
        "harmonics": fig_harmonics,
        "clipping": fig_clipping,
    },
    "03-rhythm-and-drums": {
        "drum-anatomy": fig_drum_anatomy,
    },
    "04-notes-scales-chords": {
        "keyboard-octave": fig_keyboard_octave,
        "c-major-scale": lambda: fig_scale("c-major", [0, 2, 4, 5, 7, 9, 11, 12], "WWHWWWH",
                                           "The C major scale", "All white keys from C to C: bright and familiar"),
        "a-minor-scale": lambda: fig_scale("a-minor", [9, 11, 12, 14, 16, 17, 19, 21], "WHWWHWW",
                                           "The A minor scale",
                                           "The same white keys, starting on A: darker and moodier", TEAL),
        "a-minor-pentatonic": lambda: fig_scale("a-pent", [9, 12, 14, 16, 19, 21], None,
                                                "A minor pentatonic",
                                                "Five notes, no clashes: hard to play a wrong note", PINK),
        "triads": fig_triads,
        "progression-pop": fig_progression_pop,
        "consonance": fig_consonance,
        "tension-meter": fig_tension_meter,
        "sus-resolve": fig_sus_resolve,
        "melody-question-answer": fig_melody_qa,
        "melody-steps-leaps": fig_steps_leaps,
    },
    "05-synthesis-basics": {
        "osc-shapes": lambda: fig_waveshapes("Oscillator shapes"),
        "filter": fig_filter,
        "adsr": fig_adsr,
        "lfo": fig_lfo,
        "unison": fig_unison,
        "sound-roles": fig_sound_roles,
    },
    "06-clips-and-arranging": {
        "energy-curve": fig_energy_curve,
        "workflow": fig_workflow,
        "course-track-song": lambda: song_plan("The plan for your song", SONG_ROWS,
                                               "Each block shows where a track plays. The numbers are bars"),
    },
    "07-audio-and-sampling": {
        "slices": fig_slices,
        "repitch": fig_repitch,
        "fades": fig_fades,
        "course-track-audio": lambda: song_plan("Two new tracks", SONG_ROWS + AUDIO_ROWS,
                                                "The bottom two rows are new. Everything above stays as it was"),
    },
    "08-effects-and-modulation": {
        "eq-map": fig_eq_map,
        "compression": fig_compression,
        "reverb-delay": fig_reverb_delay,
        "distortion": fig_distortion,
        "sidechain": fig_sidechain,
        "lfo-wobble": fig_lfo,
    },
    "09-mixing-and-export": {
        "mix-stage": fig_mix_stage,
        "eq-carve": fig_eq_carve,
        "headroom": fig_headroom,
    },
}


def main() -> None:
    count = 0
    for module, figs in FIGURES.items():
        out = ROOT / "modules" / module / "figures"
        out.mkdir(parents=True, exist_ok=True)
        for name, fn in figs.items():
            (out / f"{name}.svg").write_text(fn(), encoding="utf-8", newline="\n")
            count += 1
    print(f"Wrote {count} figure(s) to modules/*/figures/")


if __name__ == "__main__":
    main()
