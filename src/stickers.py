"""Telegram sticker trial set: 512x512 SVG compositions (outline added at raster time)."""

import characters as C
from kit import (GREEN, GREEN_D, GOLD, GOLD_L, RED, RED_D, MILK, INK, st, line, star4, steam,
                 sparkles, svg_doc, tulip)

F_CAP = "Phosphate"


def cap(text, y, size=64, fill="#ffffff", stroke=INK, x=256, family=F_CAP, rot=0):
    from xml.sax.saxutils import escape
    t = f' transform="rotate({rot} {x} {y})"' if rot else ""
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-weight="bold" font-size="{size}" text-anchor="middle" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{size*0.22:.1f}" stroke-linejoin="round" paint-order="stroke fill"{t}>{escape(text)}</text>')


def tag(text, x, y, size=34, fill=RED, rot=0, family="Menlo"):
    from xml.sax.saxutils import escape
    w = len(text) * size * 0.62 + 30
    return (f'<g transform="rotate({rot} {x} {y})"><rect x="{x-w/2}" y="{y-size*0.95}" width="{w}" height="{size*1.35}" rx="10" {st(fill, 6)}/>'
            f'<text x="{x}" y="{y}" font-family="{family}" font-weight="bold" font-size="{size}" text-anchor="middle" fill="#fff">{escape(text)}</text></g>')


def put(svg, x, y, s):
    """Place a 400-box drawing with its top-left at (x, y) scaled by s."""
    return f'<g transform="translate({x},{y}) scale({s})">{svg}</g>'


def terminating():
    return (f'<rect x="146" y="78" width="220" height="40" rx="10" {st("#2b2f36", 5)}/>'
            + '<text x="256" y="106" font-family="Menlo" font-weight="bold" font-size="24" text-anchor="middle" fill="#ffd36b">Terminating…</text>')


STICKERS = [
    ("01-ashadynmy", "Ашадыңмы?", lambda: put(C.abi("joy", "offer"), 46, 20, 1.02) + cap("АШАДЫҢМЫ?", 488, 66)),
    ("02-abi-kystady", "Әби кыстады (OOMKilled)", lambda:
        put(C.kuzak(("stuffed", "dizzy", "stuffed"), "shrug", stuffed=True), 70, 30, 0.98)
        + tag("OOMKilled", 256, 58, 32, RED, -6) + cap("ӘБИ КЫСТАДЫ", 492, 60)),
    ("03-nu-vsyo-poshli", "Ну всё, пошли (Terminating)", lambda:
        put(C.kuzak(("joy", "happy", "tea"), "wave"), 40, 70, 0.95) + put(C.abi("happy", "offer"), 250, 170, 0.6)
        + terminating() + cap("НУ ВСЁ, ПОШЛИ", 494, 58)),
    ("04-minem-kazanda-pesha", "Минем казанда пешә (works on my machine)", lambda:
        put(C.kuzak(("smug", "happy", "smug"), "point"), 0, 40, 0.9) + C.kazan(370, 420, 0.95)
        + steam(370, 250, 1.3, seed=2) + cap("МИНЕМ КАЗАНДА", 450, 50) + cap("ПЕШӘ", 500, 50, GOLD_L)),
    ("05-chay-vakyty", "Чәй вакыты", lambda:
        put(C.samovar("tea", boiling=True, pour=True), 40, 30, 1.0) + cap("ЧӘЙ ВАКЫТЫ", 494, 64, GOLD_L)),
    ("06-yuk", "Юк (admission denied)", lambda:
        put(C.abi("angry", "pin"), 40, 30, 1.05) + cap("ЮК!", 140, 120, RED, rot=-10)),
    ("07-atach-release", "Релиз! (Әтәч на колге)", lambda:
        line("M256,512 L256,250", 30, INK) + line("M256,512 L256,250", 18, "#d9b98a")
        + "".join(f'<ellipse cx="262" cy="{y}" rx="4" ry="10" fill="#fff" opacity="0.8"/>' for y in (300, 360, 420, 480))
        + put(C.atach(crow=True), 90, -26, 0.8) + sparkles(10, (20, 20, 492, 260), 5, (GOLD, GOLD_L, "#fff"), 8, 20)
        + cap("РЕЛИЗ!", 420, 76, GOLD_L, x=136, rot=-10)),
    ("08-koresh-resurs-mineke", "Ресурс минеке! (Көрәшчеләр)", lambda:
        put(C.koreshche("shout", "shirt", RED, GOLD), 196, 20, 0.78) + put(C.koreshche("grin", "kamzol"), -4, 40, 0.88)
        + cap("РЕСУРС МИНЕКЕ!", 496, 54)),
    ("09-chuvash-peek", "Чуваш-сосед выглядывает", lambda:
        f'<g transform="translate(384,236) rotate(-4) scale(1.05) translate(-200,-150)">{C.chuvash("grin", "peek", tongue=True)}</g>'
        + f'<rect x="16" y="16" width="290" height="480" rx="18" {st(GREEN_D, 8)}/>'
        + f'<rect x="44" y="44" width="234" height="190" rx="10" fill="none" stroke="{GOLD}" stroke-width="6"/>'
        + f'<rect x="44" y="270" width="234" height="196" rx="10" fill="none" stroke="{GOLD}" stroke-width="6"/>'
        + tulip(161, 160, 2.6, RED, GOLD)
        + f'<circle cx="276" cy="256" r="12" {st(GOLD, 5)}/>'
        + cap("А ВЫ ТУТ ЧТО,", 404, 40, x=170) + cap("КЛАСТЕР?", 452, 40, x=170)),
    ("10-chuvash-min-da-kuzak", "Мин дә кузак", lambda:
        put(C.chuvash("grin", "sit"), 50, 20, 1.0) + cap("МИН ДӘ КУЗАК", 494, 62)),
    ("11-zilant-delete-ns", "Зилант и delete ns", lambda:
        put(C.zilant("angry", fire=True), 0, 50, 1.0) + tag("delete ns", 380, 120, 30, "#2b2f36", 8)
        + line("M300,108 L470,132", 6, RED)),
    ("12-echpochmak-quorum", "Эчпочмак-кворум 2:1", lambda:
        put(C.echpochmak(("joy", "smug", "angry"), vote=(("ӘЙЕ", GREEN), ("ӘЙЕ", GREEN), ("ЮК", RED))), 40, 50, 1.05)
        + cap("2:1", 70, 80, GOLD_L)),
]


def sticker_svg(i):
    name, title, fn = STICKERS[i]
    return name, title, svg_doc(512, 512, fn(), vb="-14 -14 540 540")
