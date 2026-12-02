"""Slack emoji pack: 128x128 PNG, four animated GIFs, Latin names from CONCEPT.md.

STATIC entries are (name, body, viewBox). ANIMATED entries are (name, frames, delay)
where frames is a list of (body, viewBox) and delay is in 1/100 s.
"""

import math
from xml.sax.saxutils import escape

import characters as C
import fonts
import gags
from kit import (GREEN, GREEN_D, GOLD, GOLD_D, GOLD_L, RED, MILK, INK, st, line, tulip, tiubeteika,
                 svg_doc)


def word(text, fill=MILK, color=INK, size=150, y=250, w=380):
    """A big caption plate that reads at 128 px."""
    k = min(1.0, (w - 40) / (len(text) * size * 0.72))
    size *= k
    return (f'<rect x="{200-w/2}" y="{y-size*0.95}" width="{w}" height="{size*1.25}" rx="{size*0.3:.0f}" {st(fill, 12)}/>'
            f'<text x="200" y="{y}" font-family="{fonts.CAPS}" font-weight="900" font-size="{size:.0f}" text-anchor="middle" fill="{color}">{escape(text)}</text>')


def question(x, y, s=1.0, col=RED):
    return (f'<text x="{x}" y="{y}" font-family="{fonts.CAPS}" font-weight="900" font-size="{200*s:.0f}" text-anchor="middle" '
            f'fill="{col}" stroke="{INK}" stroke-width="{10*s:.0f}" paint-order="stroke fill">?</text>')


def padlock(x, y, s=1.0):
    b = (f'<path d="M-40,0 L-40,-50 Q-40,-90 0,-90 Q40,-90 40,-50 L40,0" fill="none" stroke="{INK}" stroke-width="26"/>'
         f'<path d="M-40,0 L-40,-50 Q-40,-90 0,-90 Q40,-90 40,-50 L40,0" fill="none" stroke="#9aa5b1" stroke-width="14"/>'
         f'<rect x="-64" y="-6" width="128" height="100" rx="16" {st(GOLD, 10)}/><circle cx="0" cy="40" r="14" fill="{INK}"/>')
    return f'<g transform="translate({x},{y}) scale({s})">{b}</g>'


def chulmak():
    """Chülmäk: a clay jug, here under a magnifying glass."""
    return (f'<path d="M150,120 L250,120 L240,160 Q330,200 320,290 Q310,380 200,385 Q90,380 80,290 Q70,200 160,160Z" {st("#c8693a", 12)}/>'
            f'<path d="M140,110 L260,110" stroke="{INK}" stroke-width="26" stroke-linecap="round"/>'
            + line("M100,260 Q200,300 300,260", 8, MILK) + gags.magnifier(280, 230, 2.0, -30))


def gubadia():
    o = [f'<ellipse cx="200" cy="360" rx="170" ry="26" {st(MILK, 10)}/>']
    cols = ["#e8b04a", "#fff6c8", "#c48a3a", "#f3d8a0", "#e8b04a"]
    for k, c in enumerate(cols):
        y = 350 - k * 46
        w = 150 - k * 18
        o.append(f'<path d="M{200-w},{y} Q{200-w},{y-50} 200,{y-52} Q{200+w},{y-50} {200+w},{y}Z" {st(c, 10)}/>')
    o.append(f'<circle cx="200" cy="112" r="16" {st("#c48a3a", 8)}/>')
    return "".join(o)


def kystybyi_wrap(cx=200, cy=230, s=1.0, pod_face=True):
    """Kystybyi as a sidecar: a flatbread with mashed potato rolled around a small pod, like a blanket."""
    dough = "#f0c27a"
    b = (f'<path d="M-150,150 Q-190,-40 -40,-120 L60,-130 Q170,-90 160,140Z" {st(dough, 10)}/>'
         f'<rect x="-62" y="-130" width="124" height="150" rx="14" {st("#2f6fb5", 10)}/>'
         + "".join(f'<circle cx="{-36+k*24}" cy="-108" r="7" fill="#4cff8a"/>' for k in range(4))
         + (f'<circle cx="-22" cy="-66" r="9" fill="{INK}"/><circle cx="22" cy="-66" r="9" fill="{INK}"/>'
            f'<path d="M-20,-40 Q0,-24 20,-40" fill="none" stroke="{INK}" stroke-width="7"/>' if pod_face else "")
         + f'<path d="M-160,-10 Q0,-60 150,-30 Q140,-10 120,-12 Q0,-36 -140,10Z" fill="#fff6e0" stroke="{INK}" stroke-width="8"/>'
         + f'<path d="M-170,0 Q-20,-50 160,-24 Q190,80 140,160 Q0,190 -150,160 Q-200,80 -170,0Z" {st(dough, 10)}/>'
         + line("M-150,0 Q-60,60 -10,170", 8, "#c48a3a")
         + "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#c48a3a"/>' for x, y in ((-110, 60), (-60, 120), (40, 40), (100, 110), (60, 150), (-130, 130))))
    return f'<g transform="translate({cx},{cy}) scale({s})">{b}</g>'


def door_wave():
    return (f'<rect x="20" y="30" width="170" height="350" rx="12" {st("#7a4a22", 10)}/>'
            f'<circle cx="168" cy="210" r="12" {st(GOLD, 6)}/>'
            + f'<g transform="translate(130,10) scale(0.72)">{C.kuzak(("cry", "joy", "cry"), "wave")}</g>')


STATIC = [
    ("ashadynmy", lambda: C.abi("joy") + question(300, 150, 0.8), "100 30 230 230"),
    ("chay-eshtenme", lambda: C.piala(170, 360, 3.2) + question(320, 220, 1.0), "0 20 400 400"),
    ("abi-oomkilled", lambda: C.kuzak(("stuffed", "dizzy", "stuffed"), "shrug", stuffed=True)
        + gags.label(200, 70, "OOM", 90, RED, family=fonts.MONO, stroke=INK), "0 0 400 400"),
    ("minem-kazanda-pesha", lambda: C.kazan(200, 360, 1.8) + line("M250,130 l40,40 l80,-90", 34, INK)
        + line("M250,130 l40,40 l80,-90", 18, "#4cff8a"), "-10 -20 420 420"),
    ("echpochmak-quorum", lambda: C.echpochmak(("joy", "smug", "angry"), vote=(("ӘЙЕ", GREEN), ("ӘЙЕ", GREEN), ("ЮК", RED))), "0 0 400 400"),
    ("chakchak-deadlock", lambda: C.chakchak(200, 360, 3.2) + padlock(200, 260, 1.3), "0 0 400 400"),
    ("zilant-fire", lambda: C.zilant("angry", fire=True, chest=False), "0 0 400 400"),
    ("shurale-chaos", lambda: C.shurale("grin", "tickle"), "0 -20 410 410"),
    ("su-anasy-secret", lambda: C.su_anasy("smug", combing=True), "20 0 380 380"),
    ("chay-vakyty", lambda: C.samovar("tea", boiling=True, pour=True), "10 -10 410 410"),
    ("ayda", lambda: word("ӘЙДӘ!", GOLD_L), "0 0 400 400"),
    ("rakhmat", lambda: word("РӘХМӘТ", MILK) + tulip(200, 120, 5, RED, GOLD), "0 0 400 400"),
    ("yuk", lambda: word("ЮК!", "#ffd9d9", RED, 190), "0 0 400 400"),
    ("aybat", lambda: word("ӘЙБӘТ", "#d8f5df", GREEN_D) + line("M140,320 l40,40 l80,-80", 30, INK) + line("M140,320 l40,40 l80,-80", 16, GREEN), "0 0 400 400"),
    ("proshchanie-v-prihozhey", door_wave, "0 0 400 400"),
    ("kolga-upgrade", lambda: gags.kolga(200, 390, 150) + f'<g transform="translate(120,-20) scale(0.4)">{C.atach(crow=True)}</g>', "80 -20 240 240"),
    ("chulmak-debug", chulmak, "0 40 400 400"),
    ("ichigi-boot", lambda: C.ichigi(200, 340, 4.2, RED, 1), "0 0 400 400"),
    ("kystybyi-sidecar", lambda: kystybyi_wrap(200, 215, 0.95), "0 0 400 400"),
    ("balesh-monolith", lambda: C.balesh(200, 370, 3.2), "10 10 380 380"),
    ("gubadia-stack", gubadia, "0 40 400 400"),
    ("atach-release", lambda: C.atach(crow=True), "0 0 400 400"),
]


def _samovar_frames():
    frames = []
    for f in range(12):
        dots = []
        for k in range(8):
            a = math.radians(k * 45 - 90 + f * 30)
            op = 0.25 + 0.75 * ((k - f) % 8) / 7
            dots.append(f'<circle cx="{200 + math.cos(a)*175:.0f}" cy="{215 + math.sin(a)*175:.0f}" r="24" fill="{GOLD}" '
                        f'stroke="{INK}" stroke-width="6" opacity="{op:.2f}"/>')
        body = "".join(dots) + f'<g transform="translate(70,70) scale(0.66)">{C.samovar("tea", boiling=True)}</g>'
        frames.append((body, "0 10 400 400"))
    return frames


def _tubeteika_frames():
    cols = [GREEN_D, RED, "#1d5fa8", GOLD_D, "#7b3fa0", "#e0662a"]
    frames = []
    for f in range(12):
        tilt = 18 * math.sin(f / 12 * 2 * math.pi)
        dy = -20 * abs(math.sin(f / 12 * 2 * math.pi))
        body = tiubeteika(200, 290 + dy, 330, cols[f % len(cols)], tilt=tilt)
        frames.append((body, "0 0 400 400"))
    return frames


def _koresh_frames():
    frames = []
    for f in range(8):
        rip = f >= 3
        body = C.koreshche("shout" if rip else "angry", "kamzol", rip=rip)
        if rip:
            body += gags.buttons_flying(200, 180, 6 + f, f, 160 + f * 20)
        frames.append((body, "0 -30 400 400"))
    return frames


def _chuvash_frames():
    frames = []
    xs = [460, 400, 330, 270, 250, 250, 250, 250, 270, 330, 400, 460, 460, 460]
    for x in xs:
        body = f'<g transform="translate({x},40) rotate(-14)">{C.chuvash_man("derp", "peek")}</g>'
        frames.append((body, "200 0 400 400"))
    return frames


ANIMATED = [
    ("samovar-loading", _samovar_frames, 8),
    ("tubeteika-party", _tubeteika_frames, 6),
    ("koresh-rip-kamzol", _koresh_frames, 14),
    ("chuvash-peek", _chuvash_frames, 9),
]


def static_svg(i):
    name, fn, vb = STATIC[i]
    return name, svg_doc(400, 400, fn(), vb=vb)


def frame_svg(body, vb):
    return svg_doc(400, 400, body, vb=vb)
