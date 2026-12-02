"""Telegram sticker set: 512x512 compositions built as one die-cut piece.

Every element touches the next one and the caption sits on a plate that
overlaps the characters, so the white border is one shape (see diecut.py).
Tatar captions carry a small Russian translation on the same plate.
"""

from xml.sax.saxutils import escape

import characters as C
import fonts
from kit import (GREEN, GREEN_D, GOLD, GOLD_L, RED, MILK, INK, st, line, svg_doc, tulip, tiubeteika)

F_CAP = fonts.CAPS
F_TR = fonts.RU


def plate(text, y, size=60, tr="", fill=MILK, color=INK, x=256, rot=0, w=None):
    """Caption plate: rounded label with the caption (one or two lines, split on |)
    and an optional translation line. y is the baseline of the first line."""
    lines = text.split("|")
    longest = max(len(t) for t in lines)
    need = longest * size * 0.86 + 50
    if w is None:
        w = min(500, need)
    if need > w:
        size *= (w - 50) / (need - 50)
    trs = max(24, size * 0.42) if tr else 0
    h = size * (1.2 + 1.02 * (len(lines) - 1)) + (trs * 1.25 if tr else 0)
    o = [f'<rect x="{x-w/2:.0f}" y="{y-size*1.02:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{min(size*0.38, 26):.0f}" {st(fill, 7)}/>']
    for i, t in enumerate(lines):
        o.append(f'<text x="{x}" y="{y + i*size*1.02:.0f}" font-family="{F_CAP}" font-weight="900" font-size="{size:.0f}" '
                 f'text-anchor="middle" fill="{color}">{escape(t)}</text>')
    if tr:
        ty = y + (len(lines) - 1) * size * 1.02 + trs * 1.15
        o.append(f'<text x="{x}" y="{ty:.0f}" font-family="{F_TR}" font-style="italic" font-weight="bold" '
                 f'font-size="{trs:.0f}" text-anchor="middle" fill="#6b4a2a">{escape(tr)}</text>')
    t = f' transform="rotate({rot} {x} {y})"' if rot else ""
    return f'<g{t}>{"".join(o)}</g>'


def tag(text, x, y, size=34, fill=RED, rot=0):
    w = len(text) * size * 0.62 + 30
    return (f'<g transform="rotate({rot} {x} {y})"><rect x="{x-w/2}" y="{y-size*0.95}" width="{w}" height="{size*1.35}" rx="10" {st(fill, 6)}/>'
            f'<text x="{x}" y="{y}" font-family="{fonts.MONO}" font-weight="bold" font-size="{size}" text-anchor="middle" fill="#fff">{escape(text)}</text></g>')


def put(svg, x, y, s, rot=0):
    """Place a 400-box drawing with its top-left at (x, y) scaled by s."""
    r = f" rotate({rot} 200 200)" if rot else ""
    return f'<g transform="translate({x},{y}) scale({s}){r}">{svg}</g>'


def terminating(x=256, y=106):
    return (f'<rect x="{x-110}" y="{y-28}" width="220" height="40" rx="10" {st("#2b2f36", 5)}/>'
            f'<text x="{x}" y="{y}" font-family="{fonts.MONO}" font-weight="bold" font-size="24" text-anchor="middle" fill="#ffd36b">Terminating…</text>')


def door():
    return (f'<rect x="16" y="16" width="290" height="440" rx="18" {st(GREEN_D, 8)}/>'
            f'<rect x="44" y="44" width="234" height="180" rx="10" fill="none" stroke="{GOLD}" stroke-width="6"/>'
            f'<rect x="44" y="252" width="234" height="176" rx="10" fill="none" stroke="{GOLD}" stroke-width="6"/>'
            + tulip(161, 150, 2.6, RED, GOLD) + f'<circle cx="276" cy="246" r="12" {st(GOLD, 5)}/>')


def shared_hat():
    """Kuzak and the Chuvash neighbour squeezed under one tiubeteika."""
    return (put(C.chuvash_man("derp", "wave", hat=False), 170, 70, 0.92)
            + put(C.kuzak(("joy", "wink", "joy"), "hug", hat=None), -10, 82, 0.92)
            + tiubeteika(250, 150, 300, GREEN_D, tilt=-4))


STICKERS = [
    ("01-ashadynmy", "Ашадыңмы? — Ты поел?", lambda:
        put(C.abi("joy", "offer"), 50, 6, 1.0) + plate("АШАДЫҢМЫ?", 452, 62, "Ты поел?")),
    ("02-abi-kystady", "Әби кыстады — OOMKilled", lambda:
        put(C.kuzak(("stuffed", "dizzy", "stuffed"), "shrug", stuffed=True), 70, 30, 0.96)
        + tag("OOMKilled", 256, 78, 32, RED, -6) + plate("ӘБИ КЫСТАДЫ", 452, 54, "Бабушка закормила")),
    ("03-nu-vsyo-poshli", "Ну всё, пошли — Terminating", lambda:
        put(C.kuzak(("joy", "happy", "tea"), "wave"), 40, 40, 0.95) + put(C.abi("happy", "offer"), 236, 140, 0.66)
        + terminating(256, 96) + plate("НУ ВСЁ, ПОШЛИ", 470, 54)),
    ("04-minem-kazanda-pesha", "Минем казанда пешә — works on my machine", lambda:
        put(C.kuzak(("smug", "happy", "smug"), "point"), 0, -10, 0.86) + C.kazan(360, 340, 0.95)
        + plate("МИНЕМ КАЗАНДА|ПЕШӘ", 400, 52, "У меня в казане варится", w=470)),
    ("05-chay-vakyty", "Чәй вакыты — Время чая", lambda:
        put(C.samovar("tea", boiling=False, pour=True), 40, 24, 1.0) + plate("ЧӘЙ ВАКЫТЫ", 456, 60, "Время чая", fill=GOLD_L)),
    ("06-yuk", "Юк! — Нет!", lambda:
        put(C.abi("angry", "pin"), 120, 70, 0.98) + plate("ЮК!", 130, 104, "Нет!", fill="#ffd9d9", color=RED, x=118, rot=-12)),
    ("07-atach-release", "Релиз! — Әтәч на колге", lambda:
        line("M256,470 L256,250", 30, INK) + line("M256,470 L256,250", 18, "#d9b98a")
        + put(C.atach(crow=True), 90, -20, 0.8) + plate("РЕЛИЗ!", 456, 70, fill=GOLD_L, rot=-4)),
    ("08-koresh-resurs-mineke", "Ресурс минеке! — Ресурс мой!", lambda:
        put(C.koreshche("shout", "shirt", RED, GOLD), 190, 10, 0.8) + put(C.koreshche("grin", "kamzol"), -4, 26, 0.88)
        + plate("РЕСУРС МИНЕКЕ!", 458, 50, "Ресурс мой!")),
    ("09-chuvash-peek", "А вы тут что, кластер? — соседка из-за двери", lambda:
        f'<g transform="translate(384,124) rotate(-8) scale(1.25) translate(-200,-150)">{C.chuvash("grin", "peek", tongue=True)}</g>'
        + door() + plate("А ВЫ ТУТ ЧТО,|КЛАСТЕР?", 420, 54, w=440, x=236)),
    ("10-chuvash-min-da-kuzak", "Мин дә кузак — Я тоже под", lambda:
        put(C.chuvash("grin", "sit"), 50, 10, 1.0) + plate("МИН ДӘ КУЗАК", 456, 58, "Я тоже под")),
    ("11-zilant-delete-ns", "Зилант и delete ns", lambda:
        put(C.zilant("angry", fire=True), 0, 40, 1.0) + line("M300,124 L420,140", 10, INK) + line("M300,124 L420,140", 4, RED)
        + tag("delete ns", 400, 140, 30, "#2b2f36", 8)),
    ("12-echpochmak-quorum", "Эчпочмак-кворум 2:1", lambda:
        put(C.echpochmak(("joy", "smug", "angry"), vote=(("ӘЙЕ", GREEN), ("ӘЙЕ", GREEN), ("ЮК", RED))), 40, 40, 1.05)
        + plate("2:1", 112, 80, fill=GOLD_L, x=100, rot=-8)),
    ("13-dezhurny-tor", "Дежурный, тор! — Дежурный, вставай!", lambda:
        put(C.atach(crow=True), 30, -6, 1.02) + plate("ДЕЖУРНЫЙ, ТОР!", 456, 50, "Дежурный, вставай!")),
    ("14-aybat-koresh", "Әйбәт көрәш — Хорошая борьба", lambda:
        put(C.koreshchelar(("love", "joy")), 30, 0, 1.12) + plate("ӘЙБӘТ КӨРӘШ", 462, 56, "Хорошая борьба")),
    ("15-chuvash-min-da-monda", "Мин дә монда — Я тоже тут", lambda:
        f'<g transform="translate(300,176) rotate(-10) scale(1.0) translate(-200,-150)">{C.chuvash_man("derp", "peek")}</g>'
        + plate("МИН ДӘ МОНДА", 458, 56, "Я тоже тут", x=230)),
    ("16-ber-tubatay", "Бер түбәтәй — ике баш", lambda:
        shared_hat() + plate("БЕР ТҮБӘТӘЙ —|ИКЕ БАШ", 410, 46, "Одна тюбетейка на двоих", w=440)),
]


import stickers_anim as A
STICKERS.extend((f"{n:02d}-{row[0]}", row[1], lambda n=n: A.scene(n))
                for n, row in enumerate(A.DATA, 17))

def sticker_svg(i, margin=0):
    name, title, fn = STICKERS[i]
    m = margin
    return name, title, svg_doc(512 + 2 * m, 512 + 2 * m, fn(), vb=f"{-m} {-m} {512 + 2*m} {512 + 2*m}")
