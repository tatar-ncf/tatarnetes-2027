#!/usr/bin/env python3
"""Rebuild out/ from src/ and data/.

    python3 build.py                 # everything
    python3 build.py stickers        # one part: characters | stickers | january
    python3 build.py january 1 2 31  # only these days

Needs rsvg-convert, magick (ImageMagick 7) and cwebp on PATH, and the
Python packages from requirements.txt (the script re-runs itself under
.venv/bin/python when they are missing).
"""

import csv
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "src"))

try:
    import numpy  # noqa: F401
except ImportError:
    venv = os.path.join(ROOT, ".venv", "bin", "python")
    if os.path.exists(venv) and sys.executable != venv:
        os.execv(venv, [venv, *sys.argv])
    raise SystemExit("missing Python packages: python3 -m venv .venv && .venv/bin/pip install -r requirements.txt")

from PIL import Image  # noqa: E402

import characters as C  # noqa: E402
import kit  # noqa: E402
import stickers as S  # noqa: E402
import wallpaper  # noqa: E402
import diecut  # noqa: E402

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


def _sticker(i):
    name, title, svg = S.sticker_svg(i, diecut.MARGIN)
    d = os.path.join(OUT, "stickers")
    tmp = os.path.join(OUT, ".tmp")
    write(os.path.join(d, "svg", f"{name}.svg"), svg)
    raw = os.path.join(tmp, f"{name}-raw.png")
    px = str(round(diecut.VIEW * diecut.SCALE))
    run("rsvg-convert", "-w", px, "-h", px, os.path.join(d, "svg", f"{name}.svg"), "-o", raw)
    res = diecut.render(Image.open(raw).convert("RGBA"), name)
    png = os.path.join(d, f"{name}.png")
    res["telegram"].save(png)
    run("cwebp", "-quiet", "-lossless", "-exact", png, "-o", os.path.join(d, f"{name}.webp"))
    pd = os.path.join(OUT, "print")
    os.makedirs(pd, exist_ok=True)
    diecut.write_svg(os.path.join(pd, f"{name}.svg"), res)
    diecut.write_pdf(os.path.join(pd, f"{name}.pdf"), res)
    return name, png, res


def stickers():
    """Stickers: Telegram WebP plus print SVG/PDF with a CutContour path; fails on any non-one-piece sticker."""
    tmp = os.path.join(OUT, ".tmp")
    os.makedirs(tmp, exist_ok=True)
    errors, done = [], []
    with ThreadPoolExecutor(JOBS) as ex:
        for f in [ex.submit(_sticker, i) for i in range(len(S.STICKERS))]:
            try:
                done.append(f.result())
            except diecut.DieCutError as e:
                errors.append(str(e))
    if errors:
        raise SystemExit("die-cut check failed:\n  " + "\n  ".join(errors))
    done.sort()
    pngs = [p for _, p, _ in done]
    pd = os.path.join(OUT, "print")
    results = [r for _, _, r in done]
    diecut.sheets(results, os.path.join(pd, "sheet-A4.pdf"), "A4")
    diecut.sheets(results, os.path.join(pd, "sheet-A3.pdf"), "A3")
    for name, _, r in done:
        w, h = r["size_mm"]
        print(f"  {name}: one piece, 1 closed cut path, {w:.1f} x {h:.1f} mm")
    # contact sheet: each sticker on a Telegram-like chat background at 512, plus a 100px row
    big = os.path.join(tmp, "stickers-big.png")
    run("magick", "montage", *pngs, "-font", FONT, "-label", "%t", "-pointsize", "18", "-tile", "4x",
        "-geometry", "400x400+16+16", "-background", "#8fb39a", big)
    small = os.path.join(tmp, "stickers-small.png")
    run("magick", "montage", *pngs, "-font", FONT, "-tile", "16x", "-geometry", "100x100+10+10", "-background", "#8fb39a", small)
    run("magick", big, small, "-background", "#8fb39a", "-gravity", "center", "-append", "-depth", "8",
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
    run("magick", a, b, "-background", "#20302a", "-gravity", "center", "-append", "-depth", "8",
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
