"""Scene grammar: settings (backgrounds), props and hero presets.

A scene string from data/days-*.tsv looks like
    "zilant.hangover+abi.katyk|katyk|kitchen"
i.e. heroes with an action preset, an object, and a setting.
"""

import random
import threading

import characters as C
from kit import (GREEN, GREEN_D, GREEN_M, GOLD, GOLD_D, GOLD_L, RED, RED_D, MILK, INK,
                 WOOD, WOOD_D, WOOD_L, ICE, SNOW, SILVER, st, line, limb, tulip, tulip_sprig,
                 tamga, puff, snowflake, star4, steam, tiubeteika, islimi_band)

# ---------------------------------------------------------------------------
# hero presets: name -> svg in the 400 box
# ---------------------------------------------------------------------------

PRESETS = {
    "kuzak.wave": lambda: C.kuzak(("happy", "joy", "happy"), "wave"),
    "kuzak.joy": lambda: C.kuzak(("joy", "joy", "wink"), "up"),
    "kuzak.stuffed": lambda: C.kuzak(("stuffed", "dizzy", "stuffed"), "shrug", stuffed=True),
    "kuzak.tea": lambda: C.kuzak(("tea", "tea", "happy"), "hold", legs="sit") + C.piala(200, 284, 1.1),
    "kuzak.steam": lambda: C.kuzak(("tea", "joy", "tea"), "up", hat=MILK, legs="sit"),
    "kuzak.shock": lambda: C.kuzak(("shock", "shock", "worried"), "shrug", look=(1, 0)),
    "kuzak.run": lambda: C.kuzak(("joy", "happy", "joy"), "up", legs="run"),
    "kuzak.hold": lambda: C.kuzak(("happy", "smug", "happy"), "hold"),
    "kuzak.hug": lambda: C.kuzak(("worried", "shock", "worried"), "hug"),
    "kuzak.hug_r": lambda: C.flip(C.kuzak(("angry", "worried", "shock"), "hug", hat=RED)),
    "kuzak.shovel": lambda: C.kuzak(("happy", "joy", "happy"), "hold") + _shovel(),
    "kuzak.point": lambda: C.kuzak(("smug", "happy", "happy"), "point"),
    "kuzak.shrug": lambda: C.kuzak(("worried", "worried", "shock"), "shrug", look=(-1, 0)),
    "zilant.sit": lambda: C.zilant("happy"),
    "zilant.fire": lambda: C.zilant("angry", fire=True),
    "zilant.hangover": lambda: C.zilant("dizzy", prop="katyk") + _ice_pack(),
    "zilant.katyk": lambda: C.zilant("joy", prop="katyk"),
    "zilant.ground": lambda: C.zilant("happy", chest=False),
    "zilant.ground_tea": lambda: C.zilant("tea", chest=False, prop="piala"),
    "abi.offer": lambda: C.abi("happy", "offer"),
    "abi.pin": lambda: C.abi("angry", "pin"),
    "abi.hips": lambda: C.abi("smug", "hips"),
    "abi.katyk": lambda: C.abi("joy", "pour") + C.katyk(232, 290, 0.8),
    "echpochmak.vote": lambda: C.echpochmak(("happy", "smug", "angry"), vote=(("ӘЙЕ", GREEN), ("ӘЙЕ", GREEN), ("ЮК", RED))),
    "echpochmak.happy": lambda: C.echpochmak(("joy", "happy", "wink")),
    "echpochmak.cry": lambda: C.echpochmak(("cry", "cry", "worried")),
    "samovar.boil": lambda: C.samovar("joy", boiling=True),
    "samovar.pour": lambda: C.samovar("tea", boiling=True, pour=True),
    "atach.crow": lambda: C.atach(crow=True),
    "atach.stand": lambda: C.atach(),
    "shurale.tickle": lambda: C.shurale("smug", "tickle"),
    "shurale.sneak": lambda: C.shurale("wink", "sneak"),
    "su_anasy.comb": lambda: C.su_anasy("smug"),
    "koresh.pair": lambda: C.koreshchelar(("grin", "shout")),
    "kysh_babai.bag": lambda: C.kysh_babai("joy"),
    "kysh_babai.rest": lambda: C.kysh_babai("tea", bag=False),
    "kar_kyzy.happy": lambda: C.kar_kyzy("happy"),
    "chuvash.wave": lambda: C.chuvash("grin", "wave"),
}

# how tall each hero is relative to the others (scale multiplier)
HEIGHT = {"kuzak": 0.85, "zilant": 1.15, "abi": 1.0, "echpochmak": 0.8, "samovar": 0.85,
          "atach": 0.8, "shurale": 1.15, "su_anasy": 1.05, "koresh": 1.2, "kysh_babai": 1.15,
          "kar_kyzy": 1.0, "chuvash": 1.0}


def _shovel():
    return (line("M250,262 L330,120", 12, INK) + line("M250,262 L330,120", 6, WOOD_L)
            + f'<path d="M318,96 L350,112 L338,140 L306,126Z" {st("#7fb6d9", 6)}/>')


def _ice_pack():
    return (f'<g transform="translate(0,0)"><path d="M150,52 Q200,20 250,52 Q246,76 200,74 Q156,76 150,52Z" {st("#7fd3ff", 6)}/>'
            + line("M170,52 l8,8 M196,46 l8,8 M222,50 l8,8", 4, "#ffffff") + "</g>")


def place(svg, cx, gy, sc):
    """Place a 400-box character with its ground point (200, 390) at (cx, gy)."""
    return f'<g transform="translate({cx - 200*sc:.1f},{gy - 390*sc:.1f}) scale({sc:.3f})">{svg}</g>'


def hero_kind(name):
    return name.split(".")[0]


# ---------------------------------------------------------------------------
# props (in the 400 box too, so they scale with heroes)
# ---------------------------------------------------------------------------

def prop(name):
    if name in ("none", ""):
        return None
    if name == "venik":
        o = [line("M200,390 L200,250", 14, INK), line("M200,390 L200,250", 8, WOOD_D)]
        o.append(f'<path d="M200,260 Q140,200 160,110 Q200,150 200,250Z" {st("#5aa04a")}/>')
        o.append(f'<path d="M200,260 Q260,200 240,110 Q200,150 200,250Z" {st("#4a8a3c")}/>')
        o.append(f'<path d="M200,250 Q190,170 200,90 Q214,170 200,250Z" {st("#68b354")}/>')
        o.append(f'<ellipse cx="260" cy="370" rx="70" ry="20" {st(WOOD)}/>'
                 f'<path d="M190,370 L198,300 L322,300 L330,370Z" {st(WOOD_L)}/>'
                 + line("M200,330 L320,330", 6, INK) + f'<ellipse cx="260" cy="300" rx="62" ry="14" {st("#7fd3ff", 6)}/>')
        return "".join(o)
    if name == "chakchak":
        return C.chakchak(200, 386, 1.6)
    if name == "katyk":
        return C.katyk(200, 386, 1.6)
    if name == "balesh":
        return f'<ellipse cx="200" cy="384" rx="110" ry="16" {st(MILK)}/>' + C.balesh(200, 380, 1.7)
    if name == "piala":
        return C.piala(160, 388, 1.6) + C.piala(250, 388, 1.6)
    if name == "samovar":
        return f'<g transform="translate(60,130) scale(0.66)">{C.samovar("happy", boiling=True)}</g>'
    if name == "kystybyi":
        return (f'<path d="M110,388 Q100,330 200,320 Q300,330 290,388Z" {st("#f0c27a")}/>'
                + line("M120,380 Q200,340 280,380", 6, "#c48a3a") + f'<ellipse cx="200" cy="388" rx="100" ry="10" {st(MILK, 6)}/>')
    if name == "sled":
        return (f'<path d="M70,340 L330,340 L320,380 L80,380Z" {st(RED)}/>'
                + line("M50,392 Q40,370 70,372 L340,392 Q360,392 360,372", 8, GOLD_D)
                + f'<path d="M110,340 Q120,250 200,250 Q290,250 290,340Z" {st("#b8322a")}/>'
                + tulip(200, 312, 1.8, GOLD, GOLD_D, 1.5))
    if name == "snowman":
        return (f'<circle cx="200" cy="320" r="70" {st(SNOW)}/><circle cx="200" cy="210" r="52" {st(SNOW)}/>'
                + f'<path d="M200,212 l40,8 l-40,8Z" {st("#ff8c1a", 5)}/>'
                + f'<circle cx="186" cy="198" r="6" fill="{INK}"/><circle cx="214" cy="198" r="6" fill="{INK}"/>'
                + tiubeteika(200, 166, 88, GREEN_D, tilt=8)
                + line("M140,290 L90,250 M260,290 L310,250", 7, WOOD_D))
    if name == "kolga":
        o = [line("M200,390 L200,20", 26, INK), line("M200,390 L200,20", 16, "#d9b98a")]
        for y in range(60, 380, 50):
            o.append(f'<ellipse cx="206" cy="{y}" rx="4" ry="9" fill="#ffffff" opacity="0.8"/>')
        return "".join(o)
    if name == "phone":
        o = [f'<rect x="150" y="190" width="100" height="190" rx="16" {st("#2b2f36")}/>',
             f'<rect x="162" y="212" width="76" height="140" rx="6" fill="#7fd3ff"/>',
             f'<text x="200" y="300" font-family="Oswald" font-weight="bold" font-size="60" text-anchor="middle" fill="{RED}">47</text>']
        for k in range(3):
            o.append(line(f"M{120-k*18},{230+k*30} q-10,10 0,20 M{280+k*18},{230+k*30} q10,10 0,20", 5, RED))
        return "".join(o)
    if name == "door":
        return ""
    raise KeyError(name)


# ---------------------------------------------------------------------------
# settings: draw the full background at W x H with the ground at gy
# ---------------------------------------------------------------------------

def _defs_carpet():
    return ('<pattern id="carpet" width="240" height="240" patternUnits="userSpaceOnUse">'
            f'<rect width="240" height="240" fill="{GREEN_D}"/>'
            '<path d="M120 66 L174 120 L120 174 L66 120 Z" fill="#12693a" stroke="#e3a81a" stroke-width="2.5"/>'
            '<path d="M120 82 L158 120 L120 158 L82 120 Z" fill="#0f5c34" stroke="#d21f2a" stroke-width="2"/>'
            + tamga(120, 120, 1, GOLD, 3)
            + tulip(120, 54, 1, RED, GOLD) + tulip(120, 186, 1, RED, GOLD, rot=180)
            + tulip(54, 120, 1, RED, GOLD, rot=-90) + tulip(186, 120, 1, RED, GOLD, rot=90)
            + '</pattern>')


def _defs_wallpaper(bg="#e9f1df", fg="#cfe0bf"):
    return ('<pattern id="wallp" width="180" height="200" patternUnits="userSpaceOnUse">'
            f'<rect width="180" height="200" fill="{bg}"/>'
            + f'<g opacity="0.9">{tulip_sprig(45, 50, 1.0, 0, fg, fg, fg)}{tulip_sprig(135, 150, 1.0, 0, fg, fg, fg)}</g>'
            + f'<circle cx="135" cy="40" r="5" fill="{fg}"/><circle cx="45" cy="150" r="5" fill="{fg}"/>'
            + '</pattern>')


DEFS = _defs_carpet() + _defs_wallpaper() + (
    '<linearGradient id="dcwall_violet" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a1f4a"/><stop offset="1" stop-color="#46316f"/></linearGradient>'
    '<linearGradient id="dcwall_green" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0f3a2c"/><stop offset="1" stop-color="#1f5d46"/></linearGradient>'
    '<linearGradient id="dcwall_warm" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a2418"/><stop offset="1" stop-color="#7a3d22"/></linearGradient>'
    '<filter id="steamblur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="28"/></filter>'

    '<linearGradient id="skyday" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fc8ee"/><stop offset="1" stop-color="#e6f4fb"/></linearGradient>'
    '<linearGradient id="skynight" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d1b3a"/><stop offset="0.7" stop-color="#2a3f72"/><stop offset="1" stop-color="#4f6aa3"/></linearGradient>'
    '<linearGradient id="dcwall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#16324a"/><stop offset="1" stop-color="#21485f"/></linearGradient>'
    '<linearGradient id="muncha" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c98a4c"/><stop offset="1" stop-color="#a86a32"/></linearGradient>'
    '<radialGradient id="glow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#fff6c8" stop-opacity="0.9"/><stop offset="1" stop-color="#fff6c8" stop-opacity="0"/></radialGradient>'
)


def _window(x, y, w, h, night=False, frost=True):
    """Carved village window (blue frame, white carved nalichnik)."""
    sky = "url(#skynight)" if night else "url(#skyday)"
    o = [f'<path d="M{x-30},{y-10} L{x+w/2},{y-70} L{x+w+30},{y-10}Z" {st("#ffffff", 8)}/>',
         f'<rect x="{x-24}" y="{y-14}" width="{w+48}" height="{h+40}" rx="8" {st("#2f6fb5", 8)}/>',
         f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{sky}" stroke="{INK}" stroke-width="8"/>']
    rnd = random.Random(int(x + y))
    for _ in range(14):
        o.append(snowflake(x + rnd.uniform(10, w - 10), y + rnd.uniform(10, h - 10), rnd.uniform(4, 10)))
    if frost:
        o.append(f'<path d="M{x},{y+h} Q{x+w*0.2},{y+h*0.7} {x+w*0.05},{y+h*0.55} Q{x+w*0.3},{y+h*0.75} {x+w*0.35},{y+h} Z" fill="#ffffff" opacity="0.7"/>')
        o.append(f'<path d="M{x+w},{y} Q{x+w*0.85},{y+h*0.2} {x+w*0.7},{y} Z" fill="#ffffff" opacity="0.6"/>')
    o.append(line(f"M{x+w/2},{y} L{x+w/2},{y+h} M{x},{y+h*0.4} L{x+w},{y+h*0.4}", 10, "#ffffff"))
    o.append(line(f"M{x+w/2},{y} L{x+w/2},{y+h} M{x},{y+h*0.4} L{x+w},{y+h*0.4}", 3, INK, 'opacity="0.4"'))
    o.append(f'<rect x="{x-36}" y="{y+h+18}" width="{w+72}" height="26" rx="6" {st("#ffffff", 6)}/>')
    for k in range(5):
        o.append(tulip(x - 10 + k * (w + 20) / 4, y + h + 36, 0.8, RED, GOLD_D, 1))
    o.append(tulip(x + w / 2, y - 30, 1.4, RED, GOLD_D, 1.2))
    return "".join(o)


_LOCAL = threading.local()


def _summer():
    return getattr(_LOCAL, "summer", False)


def _snowfall(W, H, seed, n=80, color="#ffffff"):
    rnd = random.Random(seed)
    if _summer():
        return ""
    if getattr(_LOCAL, "thaw", False):
        return "".join(f'<path d="M{x:.0f},{y:.0f} q-9,16 0,22 q9,-6 0,-22Z" fill="#7fc8f0" opacity="0.7"/>'
                       for x, y in ((rnd.uniform(0, W), rnd.uniform(0, H * 0.9)) for _ in range(n // 3)))
    return "".join(snowflake(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(5, 14), color, rnd.uniform(0.4, 0.9)) for _ in range(n))


def _house(x, gy, w, h, night, wall="#8a5a2b", plank="#6a4220", roof="#3e6f9e"):
    o = [f'<rect x="{x}" y="{gy-h}" width="{w}" height="{h}" {st(wall)}/>']
    for k in range(int(h / 34)):
        o.append(line(f"M{x+4},{gy-h+20+k*34} L{x+w-4},{gy-h+20+k*34}", 4, plank))
    o.append(f'<path d="M{x-30},{gy-h+6} L{x+w/2},{gy-h-w*0.45} L{x+w+30},{gy-h+6}Z" {st(roof)}/>')
    o.append(f'<path d="M{x-34},{gy-h+8} Q{x+w/2},{gy-h-w*0.55} {x+w+34},{gy-h+8} L{x+w+20},{gy-h-6} L{x+w/2},{gy-h-w*0.47} L{x-20},{gy-h-6}Z" fill="#ffffff"/>' if not _summer() else "")
    ww = w * 0.32
    win = "#ffd36b" if night else "#bfe3f7"
    for wx in (x + w * 0.12, x + w * 0.56):
        o.append(f'<rect x="{wx-8}" y="{gy-h*0.72-8}" width="{ww+16}" height="{ww*1.2+16}" rx="4" {st("#ffffff", 5)}/>')
        o.append(f'<rect x="{wx}" y="{gy-h*0.72}" width="{ww}" height="{ww*1.2}" fill="{win}" stroke="{INK}" stroke-width="5"/>')
        o.append(line(f"M{wx+ww/2},{gy-h*0.72} l0,{ww*1.2}", 4, INK))
    o.append(f'<rect x="{x+w*0.7}" y="{gy-h-w*0.3}" width="{w*0.1}" height="{w*0.25}" {st("#7a3a2a", 5)}/>')
    return "".join(o)


def _gate(x, gy, w, h):
    """Kapka: carved painted village gate (ingress)."""
    o = [f'<rect x="{x}" y="{gy-h}" width="{w*0.12}" height="{h}" {st("#2f8f5b")}/>',
         f'<rect x="{x+w*0.88}" y="{gy-h}" width="{w*0.12}" height="{h}" {st("#2f8f5b")}/>',
         f'<path d="M{x-20},{gy-h} L{x+w/2},{gy-h-w*0.22} L{x+w+20},{gy-h}Z" {st("#1d5fa8")}/>',
         f'<rect x="{x+w*0.12}" y="{gy-h*0.82}" width="{w*0.76}" height="{h*0.82}" {st("#3fa56d")}/>']
    for k in range(1, 6):
        xx = x + w * 0.12 + w * 0.76 * k / 6
        o.append(line(f"M{xx},{gy-h*0.82} L{xx},{gy}", 4, "#1f6e44"))
    o.append(f'<circle cx="{x+w/2}" cy="{gy-h*0.55}" r="{w*0.12}" {st(GOLD)}/>')
    o.append(tulip(x + w / 2, gy - h * 0.52, w / 160, RED, GOLD_D, 1.5))
    o.append(f'<path d="M{x+w*0.15},{gy-h*0.82} Q{x+w/2},{gy-h*1.02} {x+w*0.85},{gy-h*0.82}" fill="none" stroke="{GOLD}" stroke-width="10"/>')
    o.append(f'<path d="M{x-24},{gy-h-2} L{x+w/2},{gy-h-w*0.22-10} L{x+w+24},{gy-h-2}" fill="none" stroke="#ffffff" stroke-width="14" stroke-linecap="round"/>' if not _summer() else "")
    return "".join(o)


def _pine(x, gy, h, snow=True):
    o = [f'<rect x="{x-h*0.04}" y="{gy-h*0.15}" width="{h*0.08}" height="{h*0.15}" {st(WOOD_D, 5)}/>']
    for k in range(3):
        top = gy - h + k * h * 0.25
        wdt = h * (0.22 + k * 0.1)
        o.append(f'<path d="M{x},{top} L{x+wdt},{top+h*0.42} L{x-wdt},{top+h*0.42}Z" {st(GREEN_D, 6)}/>')
        if snow and not _summer():
            o.append(f'<path d="M{x},{top+4} L{x+wdt*0.5},{top+h*0.2} Q{x},{top+h*0.26} {x-wdt*0.5},{top+h*0.2}Z" fill="#ffffff"/>')
    return "".join(o)


def _birch(x, gy, h):
    o = [f'<rect x="{x-14}" y="{gy-h}" width="28" height="{h}" rx="10" {st("#f4f1e8", 6)}/>']
    rnd = random.Random(int(x))
    for k in range(int(h / 60)):
        y = gy - h + 30 + k * 60 + rnd.uniform(-10, 10)
        o.append(f'<rect x="{x-14+rnd.uniform(0,10)}" y="{y}" width="{rnd.uniform(8,16)}" height="6" rx="3" fill="{INK}"/>')
    o.append(line(f"M{x},{gy-h*0.7} L{x+90},{gy-h*0.95} M{x},{gy-h*0.55} L{x-80},{gy-h*0.8}", 8, "#5b4a3a"))
    return "".join(o)


def _rack(x, gy, w, h, seed):
    rnd = random.Random(seed)
    o = [f'<rect x="{x}" y="{gy-h}" width="{w}" height="{h}" rx="10" {st("#2b3440")}/>']
    n = int(h / 46)
    for k in range(n):
        y = gy - h + 16 + k * 46
        o.append(f'<rect x="{x+14}" y="{y}" width="{w-28}" height="34" rx="5" fill="#3b4655" stroke="#151a20" stroke-width="3"/>')
        for j in range(4):
            c = rnd.choice(["#4cff8a", "#4cff8a", "#4cff8a", GOLD_L, "#ff5a5a"])
            o.append(f'<circle cx="{x+30+j*18}" cy="{y+17}" r="5" fill="{c}"/>')
        o.append(f'<rect x="{x+w-80}" y="{y+12}" width="54" height="10" rx="3" fill="#202831"/>')
    o.append(tiubeteika(x + w / 2, gy - h + 4, w * 0.5, GREEN_D, tilt=rnd.choice([-8, 6])))
    return "".join(o)


def _kremlin(x, gy, s, lean=4):
    """Kazan kremlin silhouette on the far shore, Söyembikä tower leaning."""
    col = "#6f87a0"
    o = [f'<rect x="{x}" y="{gy-60*s}" width="{520*s}" height="{60*s}" fill="{col}" stroke="#3d5168" stroke-width="{3*s}"/>']
    for k in range(13):
        o.append(f'<rect x="{x+k*40*s}" y="{gy-74*s}" width="{22*s}" height="{16*s}" fill="{col}"/>')
    # round towers
    for tx in (x, x + 500 * s):
        o.append(f'<rect x="{tx-10*s}" y="{gy-140*s}" width="{40*s}" height="{140*s}" fill="{col}" stroke="#3d5168" stroke-width="{3*s}"/><path d="M{tx-14*s},{gy-140*s} L{tx+10*s},{gy-190*s} L{tx+34*s},{gy-140*s}Z" fill="{GREEN_D}" stroke="#3d5168" stroke-width="{3*s}"/>'
                 f'<path d="M{tx-12*s},{gy-142*s} L{tx+10*s},{gy-170*s} L{tx+32*s},{gy-142*s}" fill="none" stroke="#ffffff" stroke-width="{5*s}"/>')
    # Söyembikä: tiered tower, leaning
    sx_ = x + 300 * s
    tiers = [(70, 70), (56, 60), (44, 52), (32, 46), (22, 40)]
    y = gy - 60 * s
    parts = []
    for w, h in tiers:
        parts.append(f'<rect x="{sx_-w*s/2}" y="{y-h*s}" width="{w*s}" height="{h*s}" fill="#b8463a" stroke="#5a2a22" stroke-width="{3*s}"/>'
                     f'<rect x="{sx_-w*s/2+4*s}" y="{y-h*s*0.7}" width="{w*s/4}" height="{h*s*0.4}" rx="{3*s}" fill="#fff6c8"/>')
        y -= h * s
    parts.append(f'<path d="M{sx_-14*s},{y} L{sx_},{y-70*s} L{sx_+14*s},{y}Z" fill="{GREEN_D}" stroke="#5a2a22" stroke-width="{3*s}"/>')
    parts.append(f'<circle cx="{sx_}" cy="{y-76*s}" r="{6*s}" fill="{GOLD}"/>')
    o.append(f'<g transform="rotate({lean} {sx_} {gy-60*s})">{"".join(parts)}</g>')
    return "".join(o)


def setting(name, W, H, gy, seed=0):
    """Portrait formats keep the top third free of objects (clock and widgets).
    A "_thaw" suffix turns any outdoor setting into March: drops instead of snow, puddles and grass."""
    if name.endswith("_summer"):
        _LOCAL.summer = True
        try:
            base = setting(name[:-7], W, H, gy, seed)
        finally:
            _LOCAL.summer = False
        for a, b in SUMMER_SWAP:
            base = base.replace(a, b)
        return base + _summer_overlay(W, H, gy, seed)
    if name.endswith("_thaw"):
        _LOCAL.thaw = True
        try:
            base = setting(name[:-5], W, H, gy, seed)
        finally:
            _LOCAL.thaw = False
        return base + _thaw_overlay(W, H, gy, seed)
    rnd = random.Random(seed)
    portrait = H > W
    o = []
    if name in ("village", "village_night", "forest"):
        night = name == "village_night"
        o.append(f'<rect width="{W}" height="{H}" fill="url(#{"skynight" if night else "skyday"})"/>')
        if night and not portrait:
            pass
        if night:
            for _ in range(int(W * H / 40000)):
                o.append(star4(rnd.uniform(0, W), rnd.uniform(H * 0.36 if portrait else 0, gy * 0.7), rnd.uniform(4, 12), "#fff6c8"))
            if not portrait:
                o.append(f'<circle cx="{W*0.86}" cy="{H*0.14}" r="{min(W,H)*0.06}" fill="#fff6c8"/>'
                     f'<circle cx="{W*0.86+min(W,H)*0.025}" cy="{H*0.14-min(W,H)*0.015}" r="{min(W,H)*0.055}" fill="url(#skynight)"/>')
        # far hills
        o.append(f'<path d="M0,{gy-H*0.12} Q{W*0.25},{gy-H*0.22} {W*0.5},{gy-H*0.13} T{W},{gy-H*0.15} L{W},{H} L0,{H}Z" fill="{"#c9d7ea" if night else "#eef6fb"}"/>')
        if name == "forest":
            for k in range(9):
                o.append(_pine(rnd.uniform(0, W), gy - H * 0.05, rnd.uniform(H * 0.3, H * 0.55)))
            for k in range(3):
                o.append(_birch(rnd.uniform(W * 0.1, W * 0.95), gy - H * 0.02, H * 0.6))
        else:
            hs = min(W, H) * 0.38
            o.append(_house(W * 0.62, gy - H * 0.04, hs, hs * 0.75, night))
            o.append(_gate(W * 0.62 + hs + 40, gy - H * 0.04, hs * 0.75, hs * 0.65))
            o.append(_pine(W * 0.08, gy - H * 0.03, H * 0.5))
            o.append(_birch(W * 0.95, gy - H * 0.02, H * 0.55))
        o.append(f'<path d="M0,{gy-30} Q{W*0.3},{gy-70} {W*0.6},{gy-30} T{W},{gy-40} L{W},{H} L0,{H}Z" fill="#ffffff" stroke="#c7d9ea" stroke-width="6"/>')
        o.append(_snowfall(W, gy, seed, int(W * H / 60000)))
    elif name == "lake":
        o.append(f'<rect width="{W}" height="{H}" fill="url(#skyday)"/>')
        shore = gy - H * 0.22
        o.append(_kremlin(W * 0.45, shore, min(W, H) / 700, 5))
        o.append(f'<rect x="0" y="{shore}" width="{W}" height="{H-shore}" fill="#cfe6f5"/>')
        for k in range(10):
            yy = shore + 30 + k * 40
            o.append(line(f"M{rnd.uniform(0,W)},{yy} l{rnd.uniform(80,300)},0", 6, "#ffffff", 'opacity="0.8"'))
        o.append(f'<ellipse cx="{W*0.3}" cy="{gy-20}" rx="{W*0.1}" ry="{H*0.03}" fill="#3d9bd6" stroke="{INK}" stroke-width="8"/>')
        o.append(f'<path d="M0,{gy} Q{W*0.5},{gy-40} {W},{gy} L{W},{H} L0,{H}Z" fill="#ffffff" stroke="#c7d9ea" stroke-width="6"/>')
        o.append(_snowfall(W, gy, seed, int(W * H / 80000)))
    elif name == "kitchen":
        o.append(f'<rect width="{W}" height="{H}" fill="url(#wallp)"/>')
        ww = min(W, H) * 0.3
        o.append(_window(W * 0.8 - ww / 2, H * (0.4 if portrait else 0.2), ww, ww * 1.1, night=False))
        # shelf with plates
        sy = H * (0.45 if portrait else 0.2)
        o.append(f'<rect x="{W*0.36}" y="{sy}" width="{W*0.22}" height="18" rx="6" {st(WOOD)}/>')
        for k in range(4):
            px = W * 0.38 + k * W * 0.05
            o.append(f'<circle cx="{px}" cy="{sy-34}" r="34" {st(MILK, 6)}/><circle cx="{px}" cy="{sy-34}" r="20" fill="none" stroke="{RED}" stroke-width="5"/>')
        # floor: carpet runner
        o.append(f'<rect x="0" y="{gy}" width="{W}" height="{H-gy}" fill="#b98a5a"/>')
        o.append(f'<rect x="0" y="{gy}" width="{W}" height="{H-gy}" fill="url(#carpet)" opacity="0.9"/>')
        o.append(line(f"M0,{gy} L{W},{gy}", 10, INK))
    elif name == "hallway":
        o.append(f'<rect width="{W}" height="{H}" fill="url(#wallp)"/>')
        dw = min(W, H) * 0.42
        dx = W * 0.74
        o.append(f'<rect x="{dx}" y="{gy-dw*1.8}" width="{dw}" height="{dw*1.8}" {st("#7a4a22")}/>')
        o.append(f'<rect x="{dx+dw*0.12}" y="{gy-dw*1.65}" width="{dw*0.76}" height="{dw*0.7}" fill="none" stroke="#5a3214" stroke-width="10"/>')
        o.append(f'<rect x="{dx+dw*0.12}" y="{gy-dw*0.85}" width="{dw*0.76}" height="{dw*0.7}" fill="none" stroke="#5a3214" stroke-width="10"/>')
        o.append(f'<circle cx="{dx+dw*0.85}" cy="{gy-dw*0.9}" r="14" {st(GOLD, 5)}/>')
        # coat hooks with tiubeteikas
        for k in range(3):
            hx = W * 0.42 + k * W * 0.07
            hy_ = H * (0.42 if portrait else 0.3)
            o.append(f'<circle cx="{hx}" cy="{hy_}" r="10" fill="{WOOD_D}"/>' + tiubeteika(hx, hy_ + 40, 110, [GREEN_D, RED, "#1d5fa8"][k], tilt=-8 + k * 8))
        o.append(f'<rect x="0" y="{gy}" width="{W}" height="{H-gy}" fill="url(#carpet)"/>')
        o.append(line(f"M0,{gy} L{W},{gy}", 10, INK))
        # galoshes by the door
        for k in range(3):
            fx = dx - 120 - k * 110
            o.append(f'<path d="M{fx-50},{gy+40} Q{fx-54},{gy} {fx},{gy-4} Q{fx+56},{gy} {fx+56},{gy+40}Z" {st("#22262b")}/>')
    elif name == "muncha":
        o.append(f'<rect width="{W}" height="{H}" fill="url(#muncha)"/>')
        lh = 90
        for k in range(int(H / lh) + 1):
            y = k * lh
            o.append(f'<rect x="-20" y="{y+4}" width="{W+40}" height="{lh-8}" rx="{lh/2-4}" fill="{WOOD_L}" stroke="{WOOD_D}" stroke-width="6"/>')
            o.append(line(f"M{rnd.uniform(0,W*0.3)},{y+lh*0.45} l{rnd.uniform(200,600)},0 M{rnd.uniform(W*0.5,W)},{y+lh*0.55} l{rnd.uniform(200,500)},0", 4, "#c07c3e"))
        ww = min(W, H) * 0.22
        wy = H * (0.4 if portrait else 0.16)
        o.append(f'<rect x="{W*0.78}" y="{wy}" width="{ww}" height="{ww*0.8}" {st("#8fc8ee", 10)}/>'
                 + line(f"M{W*0.78+ww/2},{wy} l0,{ww*0.8}", 8, WOOD_D))
        # bench (polok)
        by = gy - H * 0.18
        o.append(f'<rect x="0" y="{by}" width="{W}" height="40" {st(WOOD)}/>')
        for k in range(6):
            o.append(f'<rect x="{W*(0.05+k*0.18)}" y="{by+40}" width="30" height="{gy-by-40}" {st(WOOD_D, 6)}/>')
        # hanging veniks
        for k in range(0 if portrait else 2):
            vx = W * (0.5 + k * 0.1)
            o.append(line(f"M{vx},0 L{vx},{H*0.18}", 5, INK))
            for j, (dx, col) in enumerate(((-34, "#4a8a3c"), (34, "#4a8a3c"), (0, "#68b354"))):
                o.append(f'<path d="M{vx},{H*0.17} Q{vx+dx-70},{H*0.27} {vx+dx*1.4-20},{H*0.38} Q{vx+dx},{H*0.33} {vx+dx*1.4+20},{H*0.38} Q{vx+dx+70},{H*0.27} {vx},{H*0.17}Z" {st(col, 6)}/>')
            o.append(f'<rect x="{vx-16}" y="{H*0.15}" width="32" height="{H*0.05}" rx="8" {st(WOOD_D, 5)}/>')
        o.append(f'<rect x="0" y="{gy}" width="{W}" height="{H-gy}" fill="{WOOD_D}"/>')
        for k in range(int(W / 160) + 1):
            o.append(line(f"M{k*160},{gy} L{k*160-60},{H}", 5, "#6a3d14"))
        o.append(line(f"M0,{gy} L{W},{gy}", 10, INK))
        for _ in range(int(W * H / 1200000) + 3):
            o.append(f'<g filter="url(#steamblur)">' + puff(rnd.uniform(W * 0.3, W), rnd.uniform(H * (0.42 if portrait else 0.1), gy * 0.75), rnd.uniform(110, 220), "#ffffff", rnd.uniform(0.35, 0.55)) + "</g>")
    elif name.startswith("datacenter"):
        wall = DC_WALLS.get(name, "dcwall")
        o.append(f'<rect width="{W}" height="{H}" fill="url(#{wall})"/>')
        rw = min(W, H) * 0.2
        rh = min(gy - H * 0.12, H * 0.5)
        xs = [W * 0.44 + k * (rw + 40) for k in range(int((W * 0.56) / (rw + 40)))]
        for k, x in enumerate(xs):
            o.append(_rack(x, gy, rw, rh, seed + k))
        o.append(f'<rect x="0" y="{gy}" width="{W}" height="{H-gy}" fill="url(#carpet)"/>')
        o.append(line(f"M0,{gy} L{W},{gy}", 10, INK))
        for k in range(int(W / 300)) if not portrait else ():
            o.append(line(f"M{k*300+100},0 Q{k*300+180},{H*0.06} {k*300+260},0", 8, "#0c1a28"))
    elif name in ("street", "kaban", "wedding", "sabantuy"):
        o.append(_more_settings(name, W, H, gy, rnd, portrait))
    else:
        raise KeyError(name)
    return "".join(o)


SUMMER_SWAP = [('fill="#ffffff" stroke="#c7d9ea"', 'fill="#7cc35a" stroke="#4e9a3a"'), ('fill="#eef6fb"', 'fill="#b9e08a"'),
               ('fill="#d7ecf8"', 'fill="#5fb0e0"'), ('fill="#cfe6f5"', 'fill="#5fb0e0"'),
               ('fill="#eaf5fc" stroke="#9cc6e0"', 'fill="#7cc35a" stroke="#4e9a3a"')]


def _summer_overlay(W, H, gy, seed):
    rnd = random.Random(seed + 91)
    o = []
    if H <= W:
        sx, sy, sr = W * 0.9, H * 0.13, H * 0.08
        o.append(f'<circle cx="{sx}" cy="{sy}" r="{sr*1.6}" fill="#fff3b0" opacity="0.5"/><circle cx="{sx}" cy="{sy}" r="{sr}" {st("#ffd84a", 8)}/>')
    for k in range(int(W / 90)):
        x = rnd.uniform(0, W)
        y = gy + rnd.uniform(-10, (H - gy) * 0.8)
        col = rnd.choice(["#ffffff", "#ffd84a", "#e0662a", "#c0392b", "#b48ee0"])
        o.append(line(f"M{x:.0f},{y:.0f} l0,-26", 4, "#2f7a3a") + f'<circle cx="{x:.0f}" cy="{y-30:.0f}" r="9" fill="{col}" stroke="{INK}" stroke-width="3"/>')
    return "".join(o)


def _thaw_overlay(W, H, gy, seed):
    rnd = random.Random(seed + 77)
    o = []
    portrait = H > W
    sx, sy, sr = W * 0.9, H * 0.13, H * 0.08
    if not portrait:
        o.append(f'<circle cx="{sx}" cy="{sy}" r="{sr*1.5}" fill="#fff3b0" opacity="0.5"/><circle cx="{sx}" cy="{sy}" r="{sr}" {st("#ffd84a", 8)}/>')
    # thawed earth with grass along the ground
    for k in range(int(W / 260) + 1):
        x = k * 260 + rnd.uniform(-60, 60)
        w = rnd.uniform(140, 260)
        y = gy + rnd.uniform(-6, 40)
        o.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{w/2:.0f}" ry="{w*0.12:.0f}" fill="#8a6a46" stroke="{INK}" stroke-width="5"/>')
        for j in range(5):
            gx = x - w * 0.3 + j * w * 0.15
            o.append(line(f"M{gx:.0f},{y:.0f} q-6,-26 4,-40 M{gx+10:.0f},{y:.0f} q8,-22 -2,-34", 6, "#3fa34d"))
    for k in range(int(W / 700) + 1):
        x = k * 700 + rnd.uniform(200, 500)
        y = gy + rnd.uniform(50, 120)
        o.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rnd.uniform(120,200):.0f}" ry="26" fill="#9fd6f5" stroke="#5aa8d8" stroke-width="6"/>'
                 + line(f"M{x-60:.0f},{y-6:.0f} l60,0", 5, "#ffffff"))
    return "".join(o)


DC_WALLS = {"datacenter_violet": "dcwall_violet", "datacenter_green": "dcwall_green", "datacenter_warm": "dcwall_warm"}
HOUSE_COLOURS = [("#2f6fb5", "#22528a", "#9c2a2a"), ("#3a8f5a", "#2a6a42", "#7a3a2a"), ("#e3a81a", "#b8841a", "#2f6fb5"),
                 ("#c0392b", "#8e2a20", "#24476b"), ("#8a5a2b", "#6a4220", "#3e6f9e")]


def _lamp(x, gy, h):
    return (line(f"M{x},{gy} L{x},{gy-h} q0,-30 40,-30", 10, INK)
            + f'<path d="M{x+20},{gy-h-34} L{x+60},{gy-h-34} L{x+52},{gy-h-6} L{x+28},{gy-h-6}Z" {st("#ffd36b", 5)}/>')


def _flags(x0, x1, y, sag, n, rnd):
    o = [f'<path d="M{x0},{y} Q{(x0+x1)/2},{y+sag} {x1},{y}" fill="none" stroke="{INK}" stroke-width="5"/>']
    for k in range(n):
        t = (k + 0.5) / n
        fx = x0 + (x1 - x0) * t
        fy = y + sag * 2 * t * (1 - t) * 2 * 0.5 * 2
        col = rnd.choice([RED, GREEN, GOLD, "#2f6fb5", MILK])
        o.append(f'<path d="M{fx-22},{fy} L{fx+22},{fy} L{fx},{fy+50}Z" {st(col, 4)}/>')
    return "".join(o)


def _more_settings(name, W, H, gy, rnd, portrait):
    o = []
    top = H * 0.36 if portrait else 0
    if name == "street":
        o.append(f'<rect width="{W}" height="{H}" fill="url(#skyday)"/>')
        o.append(_kremlin(W * 0.05, gy - H * 0.3, min(W, H) / 1100, 4))
        hs = min(W, H) * 0.3
        x = -40
        k = 0
        while x < W:
            wall, plank, roof = HOUSE_COLOURS[k % len(HOUSE_COLOURS)]
            o.append(_house(x, gy - H * 0.03, hs, hs * 0.9, False, wall, plank, roof))
            x += hs + 70
            k += 1
        o.append(f'<rect x="0" y="{gy-H*0.03}" width="{W}" height="{H}" fill="#e8eef3"/>')
        for k in range(int(W / 500) + 1):
            o.append(_lamp(k * 500 + 200, gy - H * 0.03, H * 0.28))
        o.append(f'<path d="M0,{gy-20} Q{W*0.5},{gy-50} {W},{gy-20} L{W},{H} L0,{H}Z" fill="#ffffff" stroke="#c7d9ea" stroke-width="6"/>')
        o.append(_snowfall(W, gy, 7, int(W * H / 70000)))
    elif name == "kaban":
        o.append(f'<rect width="{W}" height="{H}" fill="url(#skyday)"/>')
        shore = gy - H * 0.25
        hs = min(W, H) * 0.16
        for k in range(int(W / (hs + 60)) + 1):
            wall, plank, roof = HOUSE_COLOURS[k % len(HOUSE_COLOURS)]
            o.append(_house(k * (hs + 60) + 20, shore, hs, hs * 0.85, False, wall, plank, roof))
        o.append(f'<rect x="0" y="{shore}" width="{W}" height="{H-shore}" fill="#d7ecf8"/>')
        for k in range(14):
            yy = shore + 20 + rnd.uniform(0, gy - shore)
            xx = rnd.uniform(0, W)
            o.append(f'<path d="M{xx:.0f},{yy:.0f} q{rnd.uniform(80,200):.0f},-30 {rnd.uniform(200,420):.0f},0" fill="none" stroke="#ffffff" stroke-width="6"/>')
        for k in range(5):
            xx, yy = rnd.uniform(W * 0.1, W * 0.9), rnd.uniform(shore + 40, gy - 40)
            o.append(line(f"M{xx:.0f},{yy:.0f} l40,-20 M{xx+40:.0f},{yy-20:.0f} l20,26", 4, "#9cc6e0"))
        o.append(f'<path d="M0,{gy} Q{W*0.5},{gy-30} {W},{gy} L{W},{H} L0,{H}Z" fill="#eaf5fc" stroke="#9cc6e0" stroke-width="6"/>')
        o.append(_snowfall(W, gy, 9, int(W * H / 90000)))
    elif name == "wedding":
        o.append(f'<rect width="{W}" height="{H}" fill="#f3e3c8"/>')
        o.append(f'<rect width="{W}" height="{H}" fill="url(#wallp)" opacity="0.5"/>')
        cw = min(W, H) * 0.34
        for k in range(int(W / (cw + 120)) + 1):
            cx = k * (cw + 120) + 60
            cy = top + H * 0.08
            o.append(f'<rect x="{cx}" y="{cy}" width="{cw}" height="{cw*1.3}" fill="url(#carpet)" stroke="{GOLD_D}" stroke-width="12"/>')
        for k in range(3):
            o.append(_flags(0, W, top + H * (0.05 + k * 0.03), H * 0.08, int(W / 90), rnd))
        ty = gy - H * 0.14
        o.append(f'<rect x="0" y="{ty}" width="{W}" height="40" fill="#ffffff" stroke="{INK}" stroke-width="6"/>')
        o.append(f'<path d="M0,{ty+40} L{W},{ty+40} L{W},{ty+120} Q{W*0.5},{ty+150} 0,{ty+120}Z" fill="#ffffff" stroke="{INK}" stroke-width="6"/>')
        for k in range(int(W / 260)):
            x = k * 260 + 130
            o.append(f'<path d="M{x-50},{ty} L{x},{ty-80} L{x+50},{ty}Z" fill="#e8a83a" stroke="{INK}" stroke-width="5"/>')
        o.append(f'<rect x="0" y="{gy}" width="{W}" height="{H-gy}" fill="url(#carpet)"/>')
        o.append(line(f"M0,{gy} L{W},{gy}", 10, INK))
    elif name == "sabantuy":
        o.append(f'<rect width="{W}" height="{H}" fill="url(#skyday)"/>')
        o.append(f'<path d="M0,{gy-H*0.15} Q{W*0.3},{gy-H*0.24} {W*0.6},{gy-H*0.14} T{W},{gy-H*0.16} L{W},{H} L0,{H}Z" fill="#eef6fb"/>')
        for k in range(5):
            x = W * (0.1 + k * 0.2)
            col = [RED, GREEN, "#2f6fb5", GOLD, RED][k]
            o.append(f'<path d="M{x-90},{gy-H*0.08} L{x},{gy-H*0.08-170} L{x+90},{gy-H*0.08}Z" {st(col)}/>'
                     f'<path d="M{x-90},{gy-H*0.08} L{x+90},{gy-H*0.08} L{x+90},{gy-H*0.02} L{x-90},{gy-H*0.02}Z" {st(MILK)}/>'
                     + line(f"M{x},{gy-H*0.08-170} l0,-40", 5) + f'<path d="M{x},{gy-H*0.08-210} l40,12 l-40,12Z" fill="{GOLD}"/>')
        o.append(_flags(0, W, top + H * 0.12, H * 0.1, int(W / 80), rnd))
        o.append(f'<path d="M0,{gy-30} Q{W*0.3},{gy-70} {W*0.6},{gy-30} T{W},{gy-40} L{W},{H} L0,{H}Z" fill="#ffffff" stroke="#c7d9ea" stroke-width="6"/>')
        o.append(_snowfall(W, gy, 11, int(W * H / 70000)))
    return "".join(o)


def parse_scene(spec):
    heroes, obj, sett = spec.split("|")
    return heroes.split("+"), obj, sett


def compose(spec, W, H, gy, area, seed=0, unit=None):
    """Background + heroes laid out in area=(x0, x1). unit = px per 400-box at height 1.0."""
    heroes, obj, sett = parse_scene(spec)
    bg = setting(sett, W, H, gy, seed)
    x0, x1 = area
    unit = unit or (x1 - x0) / (len(heroes) + (0.8 if obj not in ("none", "", "door") else 0)) / 400 * 1.05
    items = []
    for h in heroes:
        items.append(("hero", h, HEIGHT.get(hero_kind(h), 1.0)))
    p = prop(obj)
    if p is not None:
        pos = 1 if len(heroes) > 1 else len(heroes)
        items.insert(pos, ("prop", p, 0.75))
    total = sum(sc for _, _, sc in items)
    o = []
    x = x0
    for kind, val, sc in items:
        wpx = (x1 - x0) * sc / total
        cx = x + wpx / 2
        svg = PRESETS[val]() if kind == "hero" else val
        s = unit * sc
        o.append(place(svg, cx, gy + 10, s))
        x += wpx
    return bg, "".join(o)
