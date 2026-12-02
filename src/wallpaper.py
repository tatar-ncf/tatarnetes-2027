"""Tear-off calendar sheets ("отрывной календарь әби") for each day."""

import datetime
import random
from xml.sax.saxutils import escape

import characters as C
import scenes
from alif import to_arab, to_latin
from kit import (GREEN, GREEN_D, GOLD, GOLD_D, GOLD_L, RED, RED_D, MILK, INK, st, line, tulip,
                 tulip_sprig, tamga, islimi_band, sparkles, rose, star4, svg_doc)

MONTHS = {1: "гыйнвар"}
WEEKDAYS = ["дүшәмбе", "сишәмбе", "чәршәмбе", "пәнҗешәмбе", "җомга", "шимбә", "якшәмбе"]

F_HEAD = "DIN Condensed"
F_BODY = "American Typewriter"
F_RU = "PT Serif"
F_SCRIPT = "Snell Roundhand"
F_ARAB = "Geeza Pro"

CARD_DEFS = (
    '<linearGradient id="cardtext" x1="0" y1="0" x2="1" y2="1">'
    '<stop offset="0" stop-color="#ff3d8b"/><stop offset="0.35" stop-color="#ffb300"/>'
    '<stop offset="0.65" stop-color="#e0006f"/><stop offset="1" stop-color="#8a2be2"/></linearGradient>'
    '<linearGradient id="goldtext" x1="0" y1="0" x2="0" y2="1">'
    '<stop offset="0" stop-color="#fff3a0"/><stop offset="0.5" stop-color="#e3a81a"/><stop offset="1" stop-color="#9c6a00"/></linearGradient>'
    '<radialGradient id="cardglow" cx="0.6" cy="0.25" r="0.75">'
    '<stop offset="0" stop-color="#ffe3f1" stop-opacity="0.85"/><stop offset="0.6" stop-color="#ffd1e8" stop-opacity="0.25"/>'
    '<stop offset="1" stop-color="#ffd1e8" stop-opacity="0"/></radialGradient>'
    '<filter id="shadow" x="-10%" y="-10%" width="130%" height="140%">'
    '<feDropShadow dx="0" dy="10" stdDeviation="10" flood-color="#000" flood-opacity="0.35"/></filter>'
)


def wrap(s, size, width, k=0.56):
    """Greedy word wrap using an average glyph width of k*size."""
    maxc = max(4, int(width / (size * k)))
    lines, cur = [], ""
    for w in s.split():
        if cur and len(cur) + 1 + len(w) > maxc:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    if cur:
        lines.append(cur)
    return lines


def fit(s, width, size, maxlines, k=0.56, minsize=20):
    while size > minsize:
        ls = wrap(s, size, width, k)
        if len(ls) <= maxlines and max(len(x) for x in ls) * size * k <= width * 1.02:
            return ls, size
        size *= 0.92
    return wrap(s, size, width, k), size


def tlines(x, y, lines, size, fill, family, weight="bold", anchor="middle", lh=1.18, extra="", style=""):
    st_ = f' font-style="{style}"' if style else ""
    out = []
    for i, ln in enumerate(lines):
        out.append(f'<text x="{x}" y="{y + i*size*lh:.1f}" font-family="{family}" font-size="{size:.1f}" '
                   f'font-weight="{weight}"{st_} text-anchor="{anchor}" fill="{fill}" {extra}>{escape(ln)}</text>')
    return "".join(out)


def date_scripts(d):
    cyr = f"{d.day} {MONTHS[d.month]} {d.year}, {WEEKDAYS[d.weekday()]}"
    return cyr, to_latin(cyr), to_arab(cyr)


# ---------------------------------------------------------------------------
# the pad
# ---------------------------------------------------------------------------

def pad(x, y, w, h, day, d, card, show_blessing, num=0.56):
    """Tear-off calendar pad on a little carved board."""
    o = []
    red = card or d.weekday() >= 5
    num_col = RED if red else GREEN_D
    # board
    o.append(f'<rect x="{x-w*0.05}" y="{y-w*0.09}" width="{w*1.1}" height="{h+w*0.13}" rx="{w*0.04}" {st("#7a4a22", w*0.012)} filter="url(#shadow)"/>')
    o.append(f'<rect x="{x-w*0.03}" y="{y-w*0.07}" width="{w*1.06}" height="{h+w*0.09}" rx="{w*0.03}" fill="none" stroke="{GOLD}" stroke-width="{w*0.006}" stroke-dasharray="{w*0.01} {w*0.012}"/>')
    o.append(f'<circle cx="{x+w/2}" cy="{y-w*0.045}" r="{w*0.018}" {st("#c0c6cc", w*0.006)}/>')
    # pages underneath (stack edge)
    for k in range(3, 0, -1):
        o.append(f'<rect x="{x+k*w*0.006}" y="{y+k*w*0.008}" width="{w}" height="{h}" fill="#efe6d0" stroke="#bfae8a" stroke-width="{w*0.003}"/>')
    # sheet
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{MILK}" stroke="#bfae8a" stroke-width="{w*0.003}"/>')
    # torn stubs at the top (binding)
    rnd = random.Random(d.day)
    tear = f"M{x},{y} L{x},{y+w*0.05}"
    n = 40
    for k in range(n + 1):
        tear += f" L{x + w*k/n:.1f},{y + w*(0.045 + rnd.uniform(-0.012, 0.012)):.1f}"
    tear += f" L{x+w},{y}Z"
    o.append(f'<path d="{tear}" fill="#e7dcc0" stroke="#bfae8a" stroke-width="{w*0.002}"/>')
    for k in range(9):
        o.append(f'<circle cx="{x + w*(0.1 + k*0.1)}" cy="{y+w*0.02}" r="{w*0.008}" fill="#7a4a22"/>')
    # header band
    hy = y + w * 0.07
    hb = w * 0.11
    o.append(f'<rect x="{x+w*0.05}" y="{hy}" width="{w*0.9}" height="{hb}" rx="{w*0.015}" fill="{GREEN_D}"/>')
    o.append(f'<text x="{x+w/2}" y="{hy+hb*0.76}" font-family="{F_HEAD}" font-weight="bold" font-size="{hb*0.7}" text-anchor="middle" fill="{GOLD_L}" letter-spacing="{w*0.008}">{MONTHS[d.month].upper()} · {d.year}</text>')
    o.append(tulip(x + w * 0.09, hy + hb * 0.6, w / 900 * 1.3, RED, GOLD, 1.2))
    o.append(tulip(x + w * 0.91, hy + hb * 0.6, w / 900 * 1.3, RED, GOLD, 1.2))
    # big day number
    ny = hy + hb + w * num * 0.84
    o.append(f'<text x="{x+w/2}" y="{ny}" font-family="{F_HEAD}" font-weight="bold" font-size="{w*num}" text-anchor="middle" fill="{num_col}">{d.day}</text>')
    if card:
        o.append(f'<text x="{x+w/2}" y="{ny}" font-family="{F_HEAD}" font-weight="bold" font-size="{w*num}" text-anchor="middle" fill="none" stroke="{GOLD}" stroke-width="{w*0.004}">{d.day}</text>')
    # weekday
    wy = ny + w * 0.1
    o.append(f'<text x="{x+w/2}" y="{wy}" font-family="{F_HEAD}" font-weight="bold" font-size="{w*0.085}" text-anchor="middle" fill="{num_col}" letter-spacing="{w*0.01}">{WEEKDAYS[d.weekday()].upper()}</text>')
    # ornament divider
    dy = wy + w * 0.05
    o.append(line(f"M{x+w*0.12},{dy} L{x+w*0.42},{dy} M{x+w*0.58},{dy} L{x+w*0.88},{dy}", w * 0.004, GOLD_D))
    o.append(tamga(x + w / 2, dy, w / 900 * 0.9, RED, 3))
    # holiday
    cy = dy + w * 0.09
    tl, ts = fit(day["holiday_tt"], w * 0.84, w * 0.058, 2)
    o.append(tlines(x + w / 2, cy, tl, ts, RED_D if red else INK, F_BODY))
    cy += ts * 1.18 * (len(tl) - 1) + w * 0.055
    rl, rs = fit(day["holiday_ru"], w * 0.84, w * 0.04, 2, k=0.5)
    o.append(tlines(x + w / 2, cy, rl, rs, "#6b5a48", F_RU, "normal", style="italic"))
    cy += rs * 1.18 * (len(rl) - 1)
    # blessing on the sheet
    if show_blessing:
        cy += w * 0.06
        o.append(line(f"M{x+w*0.3},{cy-w*0.025} L{x+w*0.7},{cy-w*0.025}", w * 0.002, "#bfae8a"))
        cy += w * 0.04
        if show_blessing == "script":
            bl, bs = fit(day["blessing_tt"], w * 0.9, w * 0.085, 3, k=0.5)
            o.append(tlines(x + w / 2, cy + bs * 0.3, bl, bs, "url(#cardtext)", F_SCRIPT, "bold",
                            extra=f'stroke="#ffffff" stroke-width="{bs*0.06:.1f}" paint-order="stroke fill"'))
            cy += bs * 1.18 * (len(bl) - 1) + bs * 0.3
        else:
            bl, bs = fit(day["blessing_tt"], w * 0.84, w * 0.052, 2)
            o.append(tlines(x + w / 2, cy, bl, bs, GREEN_D, F_BODY))
            cy += bs * 1.18 * (len(bl) - 1)
        cy += w * 0.05
        rl, rs = fit(day["blessing_ru"], w * 0.84, w * 0.036, 2, k=0.5)
        o.append(tlines(x + w / 2, cy, rl, rs, "#6b5a48", F_RU, "normal", style="italic"))
    # date in three scripts (small, bottom-left) + tulip sprig bottom-right
    cyr, lat, arab = date_scripts(d)
    fs = w * 0.026
    by = y + h - w * 0.035 - fs * 2.6
    o.append(f'<text x="{x+w*0.05}" y="{by}" font-family="{F_RU}" font-size="{fs}" fill="#6b5a48">{escape(cyr)}</text>')
    o.append(f'<text x="{x+w*0.05}" y="{by+fs*1.3}" font-family="{F_RU}" font-size="{fs}" fill="#6b5a48">{escape(lat)}</text>')
    o.append(f'<text x="{x+w*0.05}" y="{by+fs*2.7}" font-family="{F_ARAB}" font-size="{fs*1.1}" fill="#6b5a48" direction="rtl" unicode-bidi="embed" text-anchor="end">{escape(arab)}</text>')
    o.append(tulip_sprig(x + w * 0.9, y + h - w * 0.09, w / 900 * 1.4))
    if card:
        o.append(rose(x + w * 0.06, y + w * 0.2, w * 0.035))
        o.append(sparkles(10, (x + w * 0.05, y + w * 0.2, x + w * 0.95, y + w * 0.75), d.day * 3, (GOLD, "#ff7eb6", GOLD_L), w * 0.01, w * 0.03))
    return "".join(o)


# ---------------------------------------------------------------------------
# card register decorations
# ---------------------------------------------------------------------------

def card_blessing(cx, y, text, size, width):
    lines, size = fit(text, width, size, 2, k=0.5)
    out = [tlines(cx, y, lines, size, "url(#cardtext)", F_SCRIPT, "bold", lh=1.05,
                  extra=f'stroke="#ffffff" stroke-width="{size*0.09:.1f}" paint-order="stroke fill" filter="url(#shadow)"')]
    return "".join(out), y + size * 1.05 * len(lines)


def rose_cluster(x, y, r, seed):
    rnd = random.Random(seed)
    o = []
    for k in range(4):
        o.append(rose(x + rnd.uniform(-r * 1.6, r * 1.6), y + rnd.uniform(-r * 0.8, r * 0.8), r * rnd.uniform(0.7, 1.0),
                      rnd.choice(["#e8305a", "#ff6f9c", "#d81b60"])))
    return "".join(o)


def photobomb(edge, W, H, s):
    peek = C.chuvash("grin", "peek", tongue=True)
    if edge == "left":
        return f'<g transform="translate({-30},{H*0.62}) rotate(90) scale({s}) translate(-200,-400)">{peek}</g>'
    if edge == "right":
        return f'<g transform="translate({W+30},{H*0.5}) rotate(-90) scale({s}) translate(-200,-400)">{peek}</g>'
    # bottom: rises from the bottom edge
    return f'<g transform="translate({W*0.5},{H+60}) rotate(-8) scale({s}) translate(-200,-400)">{peek}</g>'


# ---------------------------------------------------------------------------
# full sheet
# ---------------------------------------------------------------------------

def sheet(day, fmt):
    d = datetime.date.fromisoformat(day["date"])
    card = day["register"] == "card"
    seed = d.toordinal()
    if fmt == "desktop":
        W, H = 3840, 2160
        gy = 1930
        bg, heroes = scenes.compose(day["scene"], W, H, gy, (1400, 3250), seed, unit=2.9)
        body = [bg]
        if card:
            body.append(f'<rect width="{W}" height="{H}" fill="url(#cardglow)"/>')
        body.append(heroes)
        body.append(pad(250, 230, 960, 1440, day, d, card, False if card else "plain"))
        if card:
            t, yb = card_blessing(2330, 300, day["blessing_tt"], 190, 1700)
            body.append(t)
            body.append(f'<text x="2300" y="{yb+20}" font-family="{F_RU}" font-style="italic" font-size="58" text-anchor="middle" fill="#7a1d4a" stroke="#ffffff" stroke-width="8" paint-order="stroke fill">{escape(day["blessing_ru"])}</text>')
            body.append(rose_cluster(3480, 200, 70, seed) + rose_cluster(1450, 1960, 80, seed + 1))
            body.append(sparkles(90, (1300, 60, 3500, 1300), seed, ("#ffffff", GOLD_L, "#ffb3d9"), 8, 34))
            body.append(f'<g transform="translate(3330,1730) scale(0.95)">{C.kitten("joy")}</g>')
        if day.get("photobomb"):
            body.append(photobomb(day["photobomb"], W, H, 1.6))
    else:
        W, H = 1290, 2796
        gy = 2600
        bg, heroes = scenes.compose(day["scene"], W, H, gy, (40, 1250), seed, unit=1.05)
        body = [bg]
        if card:
            body.append(f'<rect width="{W}" height="{H}" fill="url(#cardglow)"/>')
        body.append(pad(195, 1000, 900, 1250, day, d, card, "script" if card else "plain", num=0.42))
        body.append(heroes)
        if card:
            body.append(sparkles(40, (40, 960, 1250, 2300), seed, ("#ffffff", GOLD_L, "#ffb3d9"), 8, 26))
            body.append(rose_cluster(1080, 1010, 46, seed))
            if len(scenes.parse_scene(day["scene"])[0]) < 3:
                body.append(f'<g transform="translate(1010,2370) scale(0.62)">{C.kitten("joy")}</g>')
        if day.get("photobomb"):
            body.append(photobomb(day["photobomb"], W, H, 1.0))
    return svg_doc(W, H, "".join(body), scenes.DEFS + CARD_DEFS)
