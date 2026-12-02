"""Tear-off calendar sheets ("отрывной календарь әби") for each day."""

import datetime
import random
from xml.sax.saxutils import escape

import characters as C
import fonts
import scenes
import gags
from alif import to_arab, to_latin
from kit import (puff, tiubeteika, GREEN, GREEN_D, GOLD, GOLD_D, GOLD_L, RED, RED_D, MILK, INK, st, line, tulip,
                 tulip_sprig, tamga, islimi_band, sparkles, rose, star4, svg_doc)

MONTHS = {1: "гыйнвар", 2: "февраль", 3: "март", 4: "апрель", 5: "май", 6: "июнь", 7: "июль", 8: "август", 9: "сентябрь", 10: "октябрь", 11: "ноябрь", 12: "декабрь"}
WEEKDAYS = ["дүшәмбе", "сишәмбе", "чәршәмбе", "пәнҗешәмбе", "җомга", "шимбә", "якшәмбе"]

F_HEAD = fonts.HEAD
F_BODY = fonts.BODY
F_RU = fonts.RU
F_SCRIPT = fonts.SCRIPT
F_ARAB = fonts.ARAB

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

def tea_windows(d, breaks=3):
    """Tea breaks of the day: same formula as tatarnetes/lib/teatime.sh (tea_windows)."""
    seed = int(d.strftime("%Y%m%d"))
    mins = sorted((seed * (i * 37 + 13) + i * 101) % 1440 for i in range(1, breaks + 1))
    return [f"{m // 60:02d}:{m % 60:02d}" for m in mins]


def _frame(x, y, w, h, d):
    o = []
    o.append(f'<rect x="{x-w*0.05}" y="{y-w*0.09}" width="{w*1.1}" height="{h+w*0.13}" rx="{w*0.04}" {st("#7a4a22", w*0.012)} filter="url(#shadow)"/>')
    o.append(f'<rect x="{x-w*0.03}" y="{y-w*0.07}" width="{w*1.06}" height="{h+w*0.09}" rx="{w*0.03}" fill="none" stroke="{GOLD}" stroke-width="{w*0.006}" stroke-dasharray="{w*0.01} {w*0.012}"/>')
    o.append(f'<circle cx="{x+w/2}" cy="{y-w*0.045}" r="{w*0.018}" {st("#c0c6cc", w*0.006)}/>')
    for k in range(3, 0, -1):
        o.append(f'<rect x="{x+k*w*0.006}" y="{y+k*w*0.008}" width="{w}" height="{h}" fill="#efe6d0" stroke="#bfae8a" stroke-width="{w*0.003}"/>')
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{MILK}" stroke="#bfae8a" stroke-width="{w*0.003}"/>')
    rnd = random.Random(d.day)
    tear = f"M{x},{y} L{x},{y+w*0.05}"
    n = 40
    for k in range(n + 1):
        tear += f" L{x + w*k/n:.1f},{y + w*(0.045 + rnd.uniform(-0.012, 0.012)):.1f}"
    tear += f" L{x+w},{y}Z"
    o.append(f'<path d="{tear}" fill="#e7dcc0" stroke="#bfae8a" stroke-width="{w*0.002}"/>')
    for k in range(9):
        o.append(f'<circle cx="{x + w*(0.1 + k*0.1)}" cy="{y+w*0.02}" r="{w*0.008}" fill="#7a4a22"/>')
    return "".join(o)


def pad(x, y, w, day, d, card, show_blessing, num=0.56, extra=None, min_h=0):
    """Tear-off calendar pad on a little carved board. Height follows the content.

    show_blessing: False | "plain" | "script"; extra: None | "tea" | "kitten".
    Returns (svg, height).
    """
    o = []
    red = card or d.weekday() >= 5
    num_col = RED if red else GREEN_D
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
    if show_blessing:
        cy += w * 0.06
        o.append(line(f"M{x+w*0.3},{cy-w*0.025} L{x+w*0.7},{cy-w*0.025}", w * 0.002, "#bfae8a"))
        cy += w * 0.04
        if show_blessing == "script":
            bl, bs = fit(day["blessing_tt"], w * 0.92, w * 0.08, 3, k=0.5)
            cy += bs * 0.35
            o.append(tlines(x + w / 2, cy, bl, bs, "url(#cardtext)", F_SCRIPT, "bold", lh=1.1,
                            extra=f'stroke="#ffffff" stroke-width="{bs*0.06:.1f}" paint-order="stroke fill"'))
            cy += bs * 1.1 * (len(bl) - 1) + bs * 0.25
        else:
            bl, bs = fit(day["blessing_tt"], w * 0.84, w * 0.052, 2)
            o.append(tlines(x + w / 2, cy, bl, bs, GREEN_D, F_BODY))
            cy += bs * 1.18 * (len(bl) - 1)
        cy += w * 0.05
        rl, rs = fit(day["blessing_ru"], w * 0.84, w * 0.036, 2, k=0.5)
        o.append(tlines(x + w / 2, cy, rl, rs, "#6b5a48", F_RU, "normal", style="italic"))
        cy += rs * 1.18 * (len(rl) - 1)
    if extra == "tea":
        cy += w * 0.09
        o.append(f'<g transform="translate({x+w*0.1},{cy-w*0.085}) scale({w/900*0.3})">{C.samovar("tea", boiling=True)}</g>')
        o.append(f'<text x="{x+w*0.23}" y="{cy-w*0.02}" font-family="{F_BODY}" font-weight="bold" font-size="{w*0.04}" fill="{GOLD_D}">Чәй вакыты:</text>')
        o.append(f'<text x="{x+w*0.23}" y="{cy+w*0.035}" font-family="{F_HEAD}" font-weight="bold" font-size="{w*0.05}" fill="{GREEN_D}" letter-spacing="{w*0.004}">{"  ·  ".join(tea_windows(d))}</text>')
        cy += w * 0.05
    elif extra == "kitten":
        ks = w / 900 * 0.85
        o.append(rose(x + w * 0.24, cy + w * 0.33, w * 0.05) + rose(x + w * 0.76, cy + w * 0.34, w * 0.05))
        o.append(f'<g transform="translate({x+w/2-200*ks},{cy+w*0.02}) scale({ks})">{C.kitten("joy")}</g>')
        cy += w * 0.02 + 400 * ks
    # date in three scripts, left; tulip sprig, right
    cyr, lat, arab = date_scripts(d)
    fs = w * 0.026
    by = cy + w * 0.08
    o.append(f'<text x="{x+w*0.05}" y="{by}" font-family="{F_RU}" font-size="{fs}" fill="#6b5a48">{escape(cyr)}</text>')
    o.append(f'<text x="{x+w*0.05}" y="{by+fs*1.3}" font-family="{F_RU}" font-size="{fs}" fill="#6b5a48">{escape(lat)}</text>')
    o.append(f'<text x="{x+w*0.05}" y="{by+fs*2.7}" font-family="{F_ARAB}" font-size="{fs*1.1}" fill="#6b5a48" direction="rtl" unicode-bidi="embed" text-anchor="end">{escape(arab)}</text>')
    h = max(min_h, by + fs * 2.7 + w * 0.045 - y)
    o.append(tulip_sprig(x + w * 0.9, y + h - w * 0.07, w / 900 * 1.4))
    if card:
        o.append(rose(x + w * 0.06, y + w * 0.2, w * 0.035))
        o.append(sparkles(10, (x + w * 0.05, y + w * 0.2, x + w * 0.95, y + w * 0.75), d.day * 3, (GOLD, "#ff7eb6", GOLD_L), w * 0.01, w * 0.03))
    return _frame(x, y, w, h, d) + "".join(o), h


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


def photobomb(mode, W, H, s, pad_box=None):
    """The Chuvash neighbour sneaks into the picture without explanation."""
    man = C.chuvash_man("derp", "peek")
    if mode == "top":
        # hangs upside down from the top edge
        return f'<g transform="translate({W*0.83},{150*s}) rotate(180) scale({s}) translate(-200,-120)">{man}</g>'
    if mode == "left":
        return f'<g transform="translate({-120*s},{H*0.62}) rotate(90) scale({s}) translate(-200,-330)">{man}</g>'
    if mode == "right":
        return f'<g transform="translate({W+120*s},{H*0.55}) rotate(-90) scale({s}) translate(-200,-330)">{man}</g>'
    if mode == "sheet" and pad_box:
        # the khushpu neighbour leans out from behind the calendar sheet
        x, y, w, h = pad_box
        woman = C.chuvash("grin", "peek", tongue=True)
        return f'<g transform="translate({x+w+70*s if W > H else x+w+120*s},{y+h*0.22 if W > H else y+h*0.62}) rotate({24 if W > H else 68}) scale({s}) translate(-200,-120)">{woman}</g>'
    return ""


def wordart(cx, y, text, size, width, tr):
    """WhatsApp-greeting-card 3D WordArt: extruded, outlined, gradient, shadowed, glittering."""
    lines, size = fit(text, width, size, 2, k=0.48)
    o = []
    for i, ln in enumerate(lines):
        ty = y + size * 0.85 + i * size * 1.02
        t = escape(ln)
        base = f'x="{cx}" font-family="{F_SCRIPT}" font-size="{size:.0f}" text-anchor="middle"'
        o.append(f'<text {base} y="{ty+size*0.12:.0f}" fill="#000" opacity="0.35" filter="url(#wablur)">{t}</text>')
        for k in range(14, 0, -1):
            o.append(f'<text x="{cx+k*size*0.006:.1f}" y="{ty+k*size*0.008:.1f}" font-family="{F_SCRIPT}" font-size="{size:.0f}" text-anchor="middle" fill="#7a0f45" stroke="#4a0828" stroke-width="{size*0.02:.1f}">{t}</text>')
        o.append(f'<text {base} y="{ty:.0f}" fill="url(#cardtext)" stroke="#ffffff" stroke-width="{size*0.07:.1f}" paint-order="stroke fill">{t}</text>')
        o.append(f'<text {base} y="{ty:.0f}" fill="url(#wagloss)">{t}</text>')
        o.append(f'<text {base} y="{ty:.0f}" fill="none" stroke="{GOLD_D}" stroke-width="{size*0.012:.1f}">{t}</text>')
    yb = y + size * 1.02 * len(lines) + size * 0.25
    o.append(f'<text x="{cx}" y="{yb:.0f}" font-family="{F_RU}" font-style="italic" font-weight="bold" font-size="{size*0.3:.0f}" text-anchor="middle" fill="#7a1d4a" stroke="#ffffff" stroke-width="{size*0.05:.1f}" paint-order="stroke fill">{escape(tr)}</text>')
    return "".join(o), yb


def lens_flare(x, y, r):
    o = [f'<circle cx="{x}" cy="{y}" r="{r*2.4}" fill="url(#flare)"/>']
    o.append(f'<path d="M{x-r*3},{y} L{x+r*3},{y} M{x},{y-r*3} L{x},{y+r*3}" stroke="#ffffff" stroke-width="{r*0.08}" opacity="0.9"/>')
    o.append(f'<path d="M{x-r*1.6},{y-r*1.6} L{x+r*1.6},{y+r*1.6} M{x-r*1.6},{y+r*1.6} L{x+r*1.6},{y-r*1.6}" stroke="#ffffff" stroke-width="{r*0.05}" opacity="0.7"/>')
    for k, (dx, rr, col) in enumerate(((1.0, 0.35, "#ffd1f0"), (2.2, 0.2, "#c8f0ff"), (3.4, 0.5, "#fff3b0"))):
        o.append(f'<circle cx="{x-r*dx*2}" cy="{y+r*dx*1.2}" r="{r*rr}" fill="{col}" opacity="0.35"/>')
    return "".join(o)


def gold_frame(W, H, t):
    o = [f'<rect x="{t/2}" y="{t/2}" width="{W-t}" height="{H-t}" fill="none" stroke="url(#goldtext)" stroke-width="{t}"/>',
         f'<rect x="{t*0.18}" y="{t*0.18}" width="{W-t*0.36}" height="{H-t*0.36}" fill="none" stroke="#7a4a00" stroke-width="{t*0.06}"/>',
         f'<rect x="{t*0.95}" y="{t*0.95}" width="{W-t*1.9}" height="{H-t*1.9}" fill="none" stroke="#fff3a0" stroke-width="{t*0.08}" stroke-dasharray="{t*0.2} {t*0.14}"/>']
    for (cx, cy) in ((t, t), (W - t, t), (t, H - t), (W - t, H - t)):
        o.append(rose(cx, cy, t * 1.1) + star4(cx + t * 0.9, cy - t * 0.3, t * 0.4, "#ffffff"))
    return "".join(o)


def card_extras(W, H, seed, s, _unused=None):
    """Doves, roses, kitten and puppy in tiubeteikas, flares and glitter."""
    # portrait: the top third belongs to the lock-screen clock, so everything starts below it
    y0 = H / 3 + 40 if H > W else 0

    def Y(f):
        return y0 + f * (H - y0)
    o = [lens_flare(W * 0.9, Y(0.12), 90 * s), lens_flare(W * 0.55, Y(0.06), 50 * s)]
    o.append(C.dove(W * 0.62, Y(0.2), 1.4 * s) + C.dove(W * 0.86, Y(0.32), 1.1 * s, flip_=True))
    o.append(rose_cluster(W * 0.97, H * 0.55, 60 * s, seed) + rose_cluster(W * 0.04, H * 0.97, 60 * s, seed + 3))
    o.append(sparkles(int(110 * s * (1 - y0 / H)), (0, y0, W, H), seed, ("#ffffff", GOLD_L, "#ffb3d9", "#c8f0ff"), 6 * s, 30 * s))
    return "".join(o)


def pets(kp):
    kx, ky, ks = kp
    o = []
    o.append(f'<g transform="translate({kx-200*ks},{ky-390*ks}) scale({ks})">{C.kitten("joy")}{tiubeteika(200, 112, 120, GREEN_D, tilt=-10)}</g>')
    o.append(f'<g transform="translate({kx+170*ks},{ky-390*ks}) scale({ks})">{C.puppy("joy")}</g>')
    return "".join(o)


EXTRA_DEFS = (
    '<linearGradient id="wagloss" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff" stop-opacity="0.75"/>'
    '<stop offset="0.45" stop-color="#ffffff" stop-opacity="0"/><stop offset="1" stop-color="#ffffff" stop-opacity="0"/></linearGradient>'
    '<radialGradient id="flare"><stop offset="0" stop-color="#ffffff" stop-opacity="1"/><stop offset="0.25" stop-color="#fff6c8" stop-opacity="0.7"/>'
    '<stop offset="1" stop-color="#ffd1f0" stop-opacity="0"/></radialGradient>'
    '<filter id="wablur" x="-10%" y="-30%" width="120%" height="160%"><feGaussianBlur stdDeviation="10"/></filter>'
)


def _stage(day, x0, gy, s):
    key = day["scene"].split("|")[0]
    return f'<g transform="translate({x0:.0f},{gy - 950*s:.0f}) scale({s:.4f})">{gags.stage(key, day)}</g>'


# ---------------------------------------------------------------------------
# full sheet
# ---------------------------------------------------------------------------

def sheet(day, fmt):
    d = datetime.date.fromisoformat(day["date"])
    card = day["register"] == "card"
    seed = d.toordinal()
    setting_name = day["scene"].split("|")[1] if "|" in day["scene"] else "village"
    pb = day.get("photobomb", "")
    body = []
    if fmt == "desktop":
        W, H = 3840, 2160
        gy = 1930
        body.append(scenes.setting(setting_name, W, H, gy, seed))
        if card:
            body.append(f'<rect width="{W}" height="{H}" fill="url(#cardglow)"/>')
            body.append(card_extras(W, H, seed, 1.6, None))
        pw, px, py = 900, 130, 170
        p_svg, p_h = pad(px, py, pw, day, d, card, False if card else "plain", num=0.5, extra="tea")
        if pb == "sheet":
            body.append(photobomb("sheet", W, H, 2.0, (px, py, pw, p_h)))
        body.append(p_svg)
        if card:
            t, yb = wordart(2420, 70, day["blessing_tt"], 230, 2500, day["blessing_ru"])
            body.append(pets((1250, 1960, 0.55)))
            s = min(1.5, (gy - yb - 30) / 950)
            body.append(_stage(day, 1150 + (2650 - 1600 * s) / 2, gy, s))
            body.append(t)
            body.append(gold_frame(W, H, 46))
        else:
            body.append(_stage(day, 1130, gy, 1.68))
        if pb in ("top", "left", "right"):
            body.append(photobomb(pb, W, H, 1.5))
    else:
        W, H = 1290, 2796
        gy = 2600
        body.append(scenes.setting(setting_name, W, H, gy, seed))
        if card:
            body.append(f'<rect width="{W}" height="{H}" fill="url(#cardglow)"/>')
            body.append(card_extras(W, H, seed, 0.7, None))
        pw, px, py = 640, 70, 960
        p_svg, p_h = pad(px, py, pw, day, d, card, False, num=0.42)
        if pb == "sheet":
            body.append(photobomb("sheet", W, H, 1.3, (px, py, pw, p_h)))
        body.append(p_svg)
        if card:
            t, yb = wordart(W / 2, py + p_h + 10, day["blessing_tt"], 130, 1180, day["blessing_ru"])
            body.append(pets((990, py + p_h * 0.75, 0.55)))
            body.append(t)
        else:
            bl, bs = fit(day["blessing_tt"], 500, 62, 3, k=0.52)
            body.append(tlines(1000, py + 140, bl, bs, GREEN_D, F_BODY, extra=f'stroke="{MILK}" stroke-width="10" paint-order="stroke fill"'))
            rl, rs = fit(day["blessing_ru"], 500, 36, 3, k=0.5)
            body.append(tlines(1000, py + 140 + bs * 1.18 * len(bl) + 20, rl, rs, "#4a3a2a", F_RU, "normal", style="italic",
                               extra=f'stroke="{MILK}" stroke-width="8" paint-order="stroke fill"'))
        s = 1290 / 1600 * 1.02
        top = (yb + 40) if card else (py + p_h + 30)
        s = min(s, (gy - top) / 950)
        body.append(_stage(day, (W - 1600 * s) / 2, gy, s))
        if card:
            body.append(gold_frame(W, H, 26))
        if pb in ("top", "left", "right"):
            # no upside-down neighbour on phones: the top edge is the clock zone
            body.append(photobomb("right" if pb == "top" else pb, W, H, 0.9))
    return svg_doc(W, H, "".join(body), scenes.DEFS + CARD_DEFS + EXTRA_DEFS)
