#!/usr/bin/env python3
"""Rebuild out/ from src/ and data/.

    python3 build.py                 # everything
    python3 build.py stickers        # one part: characters | stickers | january
    python3 build.py january 1 2 31  # only these days

Needs rsvg-convert, magick (ImageMagick 7) and cwebp on PATH.
"""

import csv
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "src"))

import characters as C  # noqa: E402
import kit  # noqa: E402
import stickers as S  # noqa: E402
import wallpaper  # noqa: E402

OUT = os.path.join(ROOT, "out")
import fonts  # noqa: E402
FONT = fonts.LABEL_TTF  # labels on contact sheets
JOBS = int(os.environ.get("JOBS", "3"))


def run(*cmd):
    subprocess.run(cmd, check=True, env=fonts.env())


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def characters():
    d = os.path.join(OUT, "characters")
    names = list(C.ALL)
    for n in names:
        svg = kit.svg_doc(400, 400, C.ALL[n]())
        write(os.path.join(d, f"{n}.svg"), svg)
        run("rsvg-convert", "-w", "512", "-h", "512", os.path.join(d, f"{n}.svg"), "-o", os.path.join(d, f"{n}.png"))
    run("magick", "montage", *[os.path.join(d, f"{n}.png") for n in names], "-font", FONT, "-label", "%t",
        "-tile", "5x", "-geometry", "300x300+10+10", "-background", "#eef3e6", os.path.join(OUT, "preview-characters.png"))


def outline(raw, out, r=9):
    """White sticker outline: dilate the alpha, paint it white, put the art on top."""
    run("magick", raw, "(", "+clone", "-channel", "A", "-morphology", "Dilate", f"Disk:{r}", "+channel",
        "-fill", "white", "-colorize", "100", ")", "+swap", "-background", "none", "-compose", "over",
        "-composite", "-gravity", "center", "-extent", "512x512", out)


def stickers():
    d = os.path.join(OUT, "stickers")
    tmp = os.path.join(OUT, ".tmp")
    os.makedirs(tmp, exist_ok=True)
    pngs = []
    for i in range(len(S.STICKERS)):
        name, title, svg = S.sticker_svg(i)
        write(os.path.join(d, "svg", f"{name}.svg"), svg)
        raw = os.path.join(tmp, f"{name}.png")
        run("rsvg-convert", "-w", "512", "-h", "512", os.path.join(d, "svg", f"{name}.svg"), "-o", raw)
        png = os.path.join(d, f"{name}.png")
        outline(raw, png)
        run("cwebp", "-quiet", "-lossless", "-exact", png, "-o", os.path.join(d, f"{name}.webp"))
        pngs.append(png)
    # contact sheet: each sticker on a Telegram-like chat background at 512, plus a 100px row
    big = os.path.join(tmp, "stickers-big.png")
    run("magick", "montage", *pngs, "-font", FONT, "-label", "%t", "-pointsize", "18", "-tile", "4x",
        "-geometry", "400x400+16+16", "-background", "#8fb39a", big)
    small = os.path.join(tmp, "stickers-small.png")
    run("magick", "montage", *pngs, "-font", FONT, "-tile", "12x", "-geometry", "100x100+12+12", "-background", "#8fb39a", small)
    run("magick", big, small, "-background", "#8fb39a", "-gravity", "center", "-append",
        os.path.join(OUT, "preview-stickers.png"))


def load_days(month="2027-01"):
    with open(os.path.join(ROOT, "data", f"days-{month}.tsv"), encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def _render_day(day):
    out = []
    for fmt, size in (("desktop", ("-w", "3840")), ("phone", ("-w", "1290"))):
        svg = os.path.join(OUT, "january", fmt, "svg", f"{day['date']}.svg")
        png = os.path.join(OUT, "january", fmt, f"{day['date']}.png")
        write(svg, wallpaper.sheet(day, fmt))
        run("rsvg-convert", *size, svg, "-o", png)
        out.append(png)
    return out


def january(only=None):
    days = load_days()
    if only:
        days = [d for d in days if int(d["date"][-2:]) in only]
    with ThreadPoolExecutor(JOBS) as ex:
        list(ex.map(_render_day, days))
    if only:
        return
    tmp = os.path.join(OUT, ".tmp")
    os.makedirs(tmp, exist_ok=True)
    desk = sorted(os.path.join(OUT, "january", "desktop", f) for f in os.listdir(os.path.join(OUT, "january", "desktop")) if f.endswith(".png"))
    phone = sorted(os.path.join(OUT, "january", "phone", f) for f in os.listdir(os.path.join(OUT, "january", "phone")) if f.endswith(".png"))
    a = os.path.join(tmp, "jan-desktop.png")
    b = os.path.join(tmp, "jan-phone.png")
    run("magick", "montage", *desk, "-font", FONT, "-label", "%t", "-pointsize", "16", "-tile", "6x",
        "-geometry", "480x270+8+8", "-background", "#20302a", "-fill", "#ffffff", a)
    run("magick", "montage", *phone, "-font", FONT, "-label", "%t", "-pointsize", "16", "-tile", "16x",
        "-geometry", "180x390+6+6", "-background", "#20302a", "-fill", "#ffffff", b)
    run("magick", a, b, "-background", "#20302a", "-gravity", "center", "-append",
        os.path.join(OUT, "preview-january.png"))


def main(argv):
    parts = argv[:1] or ["characters", "stickers", "january"]
    if parts[0] == "january" and len(argv) > 1:
        january({int(x) for x in argv[1:]})
        return
    for p in parts:
        {"characters": characters, "stickers": stickers, "january": january}[p]()


if __name__ == "__main__":
    main(sys.argv[1:])
