"""Telegram custom emoji: 100x100 compositions.

Each entry is (name, svg body, viewBox). Bodies use the 400 character box;
the viewBox crops a head or an object so it fills the square.
"""

from xml.sax.saxutils import escape

import characters as C
import fonts
from kit import (GREEN, GREEN_D, GOLD, GOLD_D, GOLD_L, RED, MILK, INK, st, line, tulip, tamga,
                 tiubeteika, star4, rose, svg_doc)

LETTERS = "ӘӨҮҖҢҺ"
LETTER_NAMES = {"Ә": "ae", "Ө": "oe", "Ү": "ue", "Җ": "zhe", "Ң": "ng", "Һ": "he"}


def letter_tile(ch):
    return (f'<rect x="20" y="20" width="360" height="360" rx="70" {st(GREEN_D, 14)}/>'
            f'<rect x="44" y="44" width="312" height="312" rx="52" fill="none" stroke="{GOLD}" stroke-width="10" stroke-dasharray="22 14"/>'
            f'<text x="200" y="300" font-family="{fonts.CAPS}" font-weight="900" font-size="270" text-anchor="middle" '
            f'fill="{MILK}" stroke="{INK}" stroke-width="10" paint-order="stroke fill">{escape(ch)}</text>'
            + tulip(330, 110, 2.2, RED, GOLD))


def rosette():
    o = []
    for k in range(8):
        o.append(f'<g transform="rotate({k*45} 200 200)">{tulip(200, 120, 3.2, RED if k % 2 else GREEN, GOLD)}</g>')
    o.append(f'<circle cx="200" cy="200" r="46" {st(GOLD, 10)}/>' + tamga(200, 200, 1.6, RED, 6))
    return "".join(o)


def tea_status():
    d = "M160,190 q-30,-40 0,-80 q30,-40 0,-70 M250,190 q-30,-40 0,-80 q30,-40 0,-70"
    return (C.piala(200, 360, 3.4) + line(d, 30, INK) + line(d, 16, "#ffffff"))


def kalfak_emoji():
    """Kalfak: a soft cap with an embroidered band and a long drooping tip with a tassel."""
    return (f'<path d="M70,300 Q60,160 200,120 Q330,110 350,190 Q370,260 330,300Z" {st(MILK, 12)}/>'
            f'<path d="M300,150 Q380,170 370,260 Q360,320 330,340" fill="none" stroke="{INK}" stroke-width="40" stroke-linecap="round"/>'
            f'<path d="M300,150 Q380,170 370,260 Q360,320 330,340" fill="none" stroke="{MILK}" stroke-width="24" stroke-linecap="round"/>'
            + line("M330,340 l-6,40 M330,340 l10,40 M330,340 l24,32", 9, GOLD_D)
            + f'<circle cx="330" cy="340" r="16" {st(GOLD, 6)}/>'
            + f'<path d="M64,300 Q200,330 336,300 L336,350 Q200,380 64,350Z" {st(GREEN_D, 12)}/>'
            + "".join(tulip(100 + k * 50, 344, 1.6, RED, GOLD) for k in range(5))
            + "".join(f'<circle cx="{120 + k*40}" cy="{200 - abs(k-3)*8}" r="10" {st(GOLD_L, 4)}/>' for k in range(6)))


def tulip_emoji():
    return (line("M200,380 Q190,300 200,240", 22, INK) + line("M200,380 Q190,300 200,240", 12, GREEN)
            + f'<path d="M198,330 Q120,300 110,240 Q170,250 198,320Z" {st(GREEN, 10)}/>'
            + f'<g transform="translate(200,250)"><path d="M0,0 C-90,-10 -120,-90 -100,-180 C-70,-150 -50,-140 -36,-120 C-30,-170 -10,-200 0,-220 '
            f'C10,-200 30,-170 36,-120 C50,-140 70,-150 100,-180 C120,-90 90,-10 0,0Z" {st(RED, 12)}/>'
            f'<path d="M-34,-70 Q0,-20 34,-70" fill="none" stroke="{GOLD}" stroke-width="10" stroke-linecap="round"/></g>')


EMOJI = [
    # food statuses
    ("food-echpochmak", lambda: C.echpochmak("happy"), "20 40 360 360"),
    ("food-chakchak", lambda: C.chakchak(200, 320, 3.0), "-30 -10 460 460"),
    ("food-katyk", lambda: C.katyk(200, 360, 3.4), "40 30 320 320"),
    ("food-balesh", lambda: C.balesh(200, 340, 3.0), "30 20 340 340"),
    ("food-tea", tea_status, "20 20 360 360"),
    ("food-kazan", lambda: C.kazan(200, 340, 1.8), "-10 -20 420 420"),
    ("food-samovar", lambda: C.samovar("tea", boiling=True), "20 -10 400 400"),
    # hats
    ("hat-tiubeteika", lambda: tiubeteika(200, 280, 330, GREEN_D, tilt=-6), "10 10 380 380"),
    ("hat-tiubeteika-red", lambda: tiubeteika(200, 280, 330, RED, tilt=6), "10 10 380 380"),
    ("hat-kalfak", kalfak_emoji, "20 60 380 380"),
    # hero heads
    ("head-kuzak", lambda: C.kuzak(("joy", "happy", "joy")), "10 20 380 380"),
    ("head-abi", lambda: C.abi("joy"), "115 45 190 190"),
    ("head-zilant", lambda: C.zilant_head("joy", "open"), "0 -40 400 400"),
    ("head-shurale", lambda: C.shurale("grin", "sneak"), "80 -25 245 245"),
    ("head-atach", lambda: C.atach(crow=True), "40 10 220 220"),
    ("head-echpochmak", lambda: C.echpochmak(("smug", "joy", "wink")), "20 40 360 360"),
    ("head-samovar", lambda: C.samovar("joy"), "20 -10 400 400"),
    ("head-koreshche", lambda: C.koreshche("grin", "kamzol"), "125 -25 150 150"),
    ("head-kysh-babai", lambda: C.kysh_babai("joy"), "115 15 180 180"),
    ("head-chuvash", lambda: C.chuvash("grin", "peek", tongue=True), "100 5 215 215"),
    ("head-chuvash-man", lambda: C.chuvash_man("derp", "peek"), "92 0 215 215"),
    ("head-kitten", lambda: C.kitten("joy") + tiubeteika(200, 112, 120, GREEN_D, tilt=-10), "50 20 300 300"),
    # Tatar letters
    *[(f"letter-{LETTER_NAMES[ch]}", (lambda ch=ch: letter_tile(ch)), "0 0 400 400") for ch in LETTERS],
    # ornament
    ("ornament-tulip", tulip_emoji, "10 10 380 380"),
    ("ornament-tamga", lambda: f'<circle cx="200" cy="200" r="170" {st(GREEN_D, 14)}/>' + tamga(200, 210, 6, GOLD, 7), "0 0 400 400"),
    ("ornament-rosette", rosette, "0 0 400 400"),
    ("ornament-rose", lambda: rose(220, 200, 120), "0 0 400 400"),
    ("ornament-star", lambda: star4(200, 200, 180, GOLD_L) + star4(320, 90, 50, "#ffffff"), "0 0 400 400"),
]


def emoji_svg(i):
    name, fn, vb = EMOJI[i]
    return name, svg_doc(400, 400, fn(), vb=vb)
