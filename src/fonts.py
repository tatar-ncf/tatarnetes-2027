"""Font roles. All families are bundled in fonts/ (SIL OFL) and resolved through
fonts/fonts.conf only, so the build does not depend on system fonts.
check_coverage() verifies that every font used for Tatar text has Ә Ө Ү Җ Ң Һ."""

import os
import subprocess

HEAD = "Oswald"              # calendar numbers and headers
BODY = "PT Sans"             # Tatar text on the sheet
RU = "PT Serif"              # Russian lines (italic)
SCRIPT = "Lobster"           # greeting-card WordArt
SCRIPT2 = "Pacifico"         # small greeting-card captions
CAPS = "Rubik"               # sticker captions (weight 900)
BUBBLE = "Nunito"            # speech bubbles (weight 900)
MONO = "PT Mono"             # kubectl-ish labels
ARAB = "Noto Naskh Arabic"   # Yaña imlâ date line

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT_DIR = os.path.join(ROOT, "fonts")
CONF = os.path.join(FONT_DIR, "fonts.conf")
LABEL_TTF = os.path.join(FONT_DIR, "ptsans", "PT_Sans-Web-Bold.ttf")

TATAR = "ӘәӨөҮүҖҗҢңҺһЁё"
ARABIC = "ئاەبوگدېژجزیكلمنڭۇۆپرستۈفخھچشى"


def env():
    """Environment for rsvg-convert: fontconfig backend + bundled fonts only."""
    e = dict(os.environ)
    e["PANGOCAIRO_BACKEND"] = "fc"
    e["FONTCONFIG_FILE"] = CONF
    return e


def _charset(path):
    out = subprocess.run(["fc-query", "--format=%{charset}\n", path], capture_output=True, text=True, check=True).stdout
    ranges = []
    for r in out.split("\n")[0].split():
        a, _, b = r.partition("-")
        ranges.append((int(a, 16), int(b or a, 16)))
    return ranges


def check_coverage():
    bad = []
    for fam in sorted(os.listdir(FONT_DIR)):
        d = os.path.join(FONT_DIR, fam)
        if not os.path.isdir(d):
            continue
        need = ARABIC if fam == "notonaskharabic" else TATAR
        for f in os.listdir(d):
            if not f.endswith(".ttf"):
                continue
            cs = _charset(os.path.join(d, f))
            miss = [c for c in need if not any(a <= ord(c) <= b for a, b in cs)]
            if miss:
                bad.append(f"{fam}/{f}: missing {''.join(miss)}")
    return bad
