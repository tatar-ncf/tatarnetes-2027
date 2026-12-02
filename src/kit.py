"""Shared drawing kit: palette, outline style, faces, tiubeteika, ornament, effects.

Every function returns an SVG fragment (string). Characters are drawn in a
400x400 box with the ground line near y=390 and are placed with transforms.
"""

import math
import random

# --- palette (brand: tatarnetes/brand, tatarnetes-ui/assets) ---------------
GREEN = "#1f8a4c"
GREEN_D = "#0f5c34"
GREEN_M = "#12693a"
GOLD = "#e3a81a"
GOLD_D = "#b07c0a"
GOLD_L = "#f6d26b"
RED = "#d21f2a"
RED_D = "#9c141d"
MILK = "#fbf6e9"
INK = "#2b1d14"          # outline
SKIN = "#f4c9a2"
SKIN_S = "#e2a77c"
BLUSH = "#f28b8b"
PEA = "#9fd043"
PEA_S = "#78a82a"
PEA_L = "#d8f09a"
WOOD = "#b5733a"
WOOD_D = "#86501f"
WOOD_L = "#d39a5c"
SNOW = "#ffffff"
ICE = "#d3e9f6"
SILVER = "#d5dbe2"
SILVER_D = "#9aa5b1"
PINK = "#ff7eb6"

OW = 8  # default outline width in the 400-unit character box


def st(fill, w=OW, extra=""):
    """fill + standard dark outline."""
    return (f'fill="{fill}" stroke="{INK}" stroke-width="{w}" '
            f'stroke-linejoin="round" stroke-linecap="round" {extra}')


def line(d, w=OW, color=INK, extra=""):
    return (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" '
            f'stroke-linecap="round" stroke-linejoin="round" {extra}/>')


def g(content, tr=""):
    return f'<g transform="{tr}">{content}</g>' if tr else f"<g>{content}</g>"


def limb(d, w=22, fill=GREEN, ow=OW):
    """A thick outlined limb drawn along a path (outline under, colour over)."""
    return (line(d, w + 2 * ow * 0.75, INK) + line(d, w, fill))


def star4(x, y, r, fill=GOLD_L, rot=0):
    """Four-point sparkle."""
    k = r * 0.28
    d = (f"M{x},{y-r} Q{x+k},{y-k} {x+r},{y} Q{x+k},{y+k} {x},{y+r} "
         f"Q{x-k},{y+k} {x-r},{y} Q{x-k},{y-k} {x},{y-r}Z")
    t = f' transform="rotate({rot} {x} {y})"' if rot else ""
    return f'<path d="{d}" fill="{fill}"{t}/>'


def sparkles(n, box, seed, colors=(SNOW, GOLD_L, "#fff3b0"), rmin=6, rmax=26):
    rnd = random.Random(seed)
    x0, y0, x1, y1 = box
    out = []
    for _ in range(n):
        x = rnd.uniform(x0, x1)
        y = rnd.uniform(y0, y1)
        r = rnd.uniform(rmin, rmax)
        c = rnd.choice(colors)
        if rnd.random() < 0.7:
            out.append(star4(x, y, r, c, rnd.choice([0, 0, 45])))
        else:
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r*0.22:.1f}" fill="{c}"/>')
    return "".join(out)


# --- faces ------------------------------------------------------------------

def _eye_dot(x, y, s, look=(0, 0)):
    lx, ly = look
    return (f'<ellipse cx="{x+lx*s}" cy="{y+ly*s}" rx="{5.5*s}" ry="{7.5*s}" fill="{INK}"/>'
            f'<circle cx="{x+lx*s+1.8*s}" cy="{y+ly*s-2.8*s}" r="{2.2*s}" fill="#fff"/>')


def _eye_big(x, y, s, look=(0, 0)):
    lx, ly = look
    return (f'<ellipse cx="{x}" cy="{y}" rx="{10*s}" ry="{12*s}" fill="#fff" stroke="{INK}" stroke-width="{3*s}"/>'
            f'<circle cx="{x+lx*3*s}" cy="{y+ly*3*s+1*s}" r="{5*s}" fill="{INK}"/>'
            f'<circle cx="{x+lx*3*s+1.8*s}" cy="{y+ly*3*s-1.5*s}" r="{1.8*s}" fill="#fff"/>')


def _arc_eye(x, y, s, up=True):
    k = -1 if up else 1
    return line(f"M{x-7*s},{y+3*s*(-k)} Q{x},{y+9*s*k} {x+7*s},{y+3*s*(-k)}", 3.6 * s)


def face(cx, cy, s=1.0, expr="happy", look=(0, 0), blush=True, gap=17, mdy=0):
    """A cartoon face centred at (cx, cy). s scales; gap = half eye distance."""
    ex1, ex2 = cx - gap * s, cx + gap * s
    ey = cy - 4 * s
    my = cy + 12 * s + mdy
    o = []
    w = 3.6 * s
    if blush and expr not in ("angry",):
        br = 1.25 if expr == "stuffed" else 1
        o.append(f'<ellipse cx="{ex1-6*s}" cy="{ey+13*s}" rx="{8*s*br}" ry="{5*s*br}" fill="{BLUSH}" opacity="0.8"/>')
        o.append(f'<ellipse cx="{ex2+6*s}" cy="{ey+13*s}" rx="{8*s*br}" ry="{5*s*br}" fill="{BLUSH}" opacity="0.8"/>')
    if expr == "happy":
        o += [_eye_dot(ex1, ey, s, look), _eye_dot(ex2, ey, s, look),
              line(f"M{cx-9*s},{my-2*s} Q{cx},{my+8*s} {cx+9*s},{my-2*s}", w)]
    elif expr == "joy":
        o += [_arc_eye(ex1, ey, s), _arc_eye(ex2, ey, s),
              f'<path d="M{cx-11*s},{my-4*s} Q{cx},{my-1*s} {cx+11*s},{my-4*s} Q{cx+9*s},{my+14*s} {cx},{my+14*s} Q{cx-9*s},{my+14*s} {cx-11*s},{my-4*s}Z" fill="#7a1d1d" stroke="{INK}" stroke-width="{w*0.8}" stroke-linejoin="round"/>',
              f'<ellipse cx="{cx}" cy="{my+9*s}" rx="{5.5*s}" ry="{3.5*s}" fill="#f06b6b"/>']
    elif expr == "tea":
        o += [_arc_eye(ex1, ey + 3 * s, s, up=False), _arc_eye(ex2, ey + 3 * s, s, up=False),
              line(f"M{cx-6*s},{my} Q{cx},{my+5*s} {cx+6*s},{my}", w)]
    elif expr == "sleepy":
        o += [line(f"M{ex1-7*s},{ey+2*s} L{ex1+7*s},{ey+2*s}", w), line(f"M{ex2-7*s},{ey+2*s} L{ex2+7*s},{ey+2*s}", w),
              f'<ellipse cx="{cx}" cy="{my+2*s}" rx="{4*s}" ry="{5*s}" fill="#7a1d1d" stroke="{INK}" stroke-width="{w*0.7}"/>']
    elif expr == "smug":
        o += [_eye_dot(ex1, ey + 1 * s, s, (1, 0)), _eye_dot(ex2, ey + 1 * s, s, (1, 0)),
              line(f"M{ex1-9*s},{ey-4*s} L{ex1+8*s},{ey-3*s}", w * 1.1), line(f"M{ex2-8*s},{ey-3*s} L{ex2+9*s},{ey-4*s}", w * 1.1),
              line(f"M{cx-8*s},{my} Q{cx+2*s},{my+6*s} {cx+11*s},{my-5*s}", w)]
    elif expr == "shock":
        o += [_eye_big(ex1, ey, s, look), _eye_big(ex2, ey, s, look),
              f'<ellipse cx="{cx}" cy="{my+4*s}" rx="{6*s}" ry="{8*s}" fill="#7a1d1d" stroke="{INK}" stroke-width="{w*0.8}"/>']
    elif expr == "angry":
        o += [_eye_dot(ex1, ey + 2 * s, s), _eye_dot(ex2, ey + 2 * s, s),
              line(f"M{ex1-10*s},{ey-10*s} L{ex1+8*s},{ey-3*s}", w * 1.3), line(f"M{ex2-8*s},{ey-3*s} L{ex2+10*s},{ey-10*s}", w * 1.3),
              line(f"M{cx-10*s},{my+5*s} Q{cx},{my-4*s} {cx+10*s},{my+5*s}", w)]
    elif expr == "shout":
        o += [line(f"M{ex1-8*s},{ey-6*s} L{ex1+7*s},{ey}", w * 1.2), line(f"M{ex1-8*s},{ey+6*s} L{ex1+7*s},{ey}", w * 1.2),
              line(f"M{ex2+8*s},{ey-6*s} L{ex2-7*s},{ey}", w * 1.2), line(f"M{ex2+8*s},{ey+6*s} L{ex2-7*s},{ey}", w * 1.2),
              f'<path d="M{cx-13*s},{my-5*s} L{cx+13*s},{my-5*s} Q{cx+12*s},{my+18*s} {cx},{my+18*s} Q{cx-12*s},{my+18*s} {cx-13*s},{my-5*s}Z" fill="#7a1d1d" stroke="{INK}" stroke-width="{w*0.8}" stroke-linejoin="round"/>',
              f'<ellipse cx="{cx}" cy="{my+12*s}" rx="{6*s}" ry="{3.5*s}" fill="#f06b6b"/>']
    elif expr == "stuffed":
        o += [line(f"M{ex1-7*s},{ey-5*s} L{ex1+6*s},{ey} L{ex1-7*s},{ey+5*s}", w),
              line(f"M{ex2+7*s},{ey-5*s} L{ex2-6*s},{ey} L{ex2+7*s},{ey+5*s}", w),
              line(f"M{cx-9*s},{my+2*s} q{3*s},{-4*s} {6*s},0 q{3*s},{4*s} {6*s},0 q{3*s},{-4*s} {6*s},0", w)]
    elif expr == "dizzy":
        for ex in (ex1, ex2):
            o.append(line(f"M{ex},{ey} m{-1*s},0 a{2*s},{2*s} 0 1,1 {3*s},0 a{4*s},{4*s} 0 1,1 {-7*s},0 a{6*s},{6*s} 0 1,1 {11*s},0", w * 0.8))
        o.append(line(f"M{cx-9*s},{my+4*s} q{4.5*s},{-6*s} {9*s},0 q{4.5*s},{6*s} {9*s},0", w))
    elif expr == "love":
        for ex in (ex1, ex2):
            o.append(f'<path d="M{ex},{ey+7*s} C{ex-14*s},{ey-2*s} {ex-7*s},{ey-12*s} {ex},{ey-4*s} C{ex+7*s},{ey-12*s} {ex+14*s},{ey-2*s} {ex},{ey+7*s}Z" fill="{RED}" stroke="{INK}" stroke-width="{2.5*s}"/>')
        o.append(line(f"M{cx-9*s},{my-2*s} Q{cx},{my+8*s} {cx+9*s},{my-2*s}", w))
    elif expr == "wink":
        o += [_eye_dot(ex1, ey, s), _arc_eye(ex2, ey, s),
              line(f"M{cx-10*s},{my-1*s} Q{cx},{my+8*s} {cx+10*s},{my-1*s}", w),
              f'<path d="M{cx+1*s},{my+3*s} q{4*s},{9*s} {8*s},{1*s}" fill="#f06b6b" stroke="{INK}" stroke-width="{2.5*s}"/>']
    elif expr == "grin":
        o += [_arc_eye(ex1, ey, s), _arc_eye(ex2, ey, s),
              f'<path d="M{cx-16*s},{my-6*s} Q{cx},{my-2*s} {cx+16*s},{my-6*s} Q{cx+13*s},{my+14*s} {cx},{my+14*s} Q{cx-13*s},{my+14*s} {cx-16*s},{my-6*s}Z" fill="#fff" stroke="{INK}" stroke-width="{w*0.8}" stroke-linejoin="round"/>',
              line(f"M{cx-14*s},{my+1*s} Q{cx},{my+5*s} {cx+14*s},{my+1*s}", w * 0.55)]
    elif expr == "cry":
        o += [_arc_eye(ex1, ey + 2 * s, s, up=False), _arc_eye(ex2, ey + 2 * s, s, up=False),
              f'<path d="M{ex1},{ey+6*s} q{-3*s},{14*s} 0,{22*s} q{3*s},{-8*s} 0,{-22*s}" fill="#7fd3ff" stroke="{INK}" stroke-width="{1.8*s}"/>',
              f'<path d="M{ex2},{ey+6*s} q{-3*s},{14*s} 0,{22*s} q{3*s},{-8*s} 0,{-22*s}" fill="#7fd3ff" stroke="{INK}" stroke-width="{1.8*s}"/>',
              line(f"M{cx-9*s},{my+5*s} Q{cx},{my-3*s} {cx+9*s},{my+5*s}", w)]
    elif expr == "derp":
        # crossed eyes, tongue out, lopsided grin
        for ex, lx in ((ex1, 1), (ex2, -1)):
            o.append(f'<circle cx="{ex}" cy="{ey}" r="{10*s}" fill="#fff" stroke="{INK}" stroke-width="{3*s}"/>')
            o.append(f'<circle cx="{ex+lx*4.5*s}" cy="{ey+1*s}" r="{4.5*s}" fill="{INK}"/>')
        o.append(f'<path d="M{cx-17*s},{my-6*s} Q{cx},{my-1*s} {cx+15*s},{my-9*s} Q{cx+12*s},{my+12*s} {cx-2*s},{my+12*s} Q{cx-15*s},{my+10*s} {cx-17*s},{my-6*s}Z" fill="#7a1d1d" stroke="{INK}" stroke-width="{w*0.8}" stroke-linejoin="round"/>')
        o.append(f'<rect x="{cx-9*s}" y="{my-5*s}" width="{7*s}" height="{6*s}" fill="#fff" stroke="{INK}" stroke-width="{1.5*s}"/>')
        o.append(f'<path d="M{cx-1*s},{my+4*s} q{2*s},{18*s} {11*s},{14*s} q{6*s},{-4*s} {3*s},{-16*s}Z" fill="#f06b6b" stroke="{INK}" stroke-width="{2.5*s}"/>')
        o.append(line(f"M{cx+4*s},{my+8*s} l{1*s},{8*s}", 1.5 * s, "#c04848"))
    elif expr == "worried":
        o += [_eye_dot(ex1, ey + 1 * s, s, look), _eye_dot(ex2, ey + 1 * s, s, look),
              line(f"M{ex1-8*s},{ey-7*s} L{ex1+7*s},{ey-11*s}", w), line(f"M{ex2-7*s},{ey-11*s} L{ex2+8*s},{ey-7*s}", w),
              line(f"M{cx-9*s},{my+3*s} q{4.5*s},{-4*s} {9*s},0 q{4.5*s},{4*s} {9*s},0", w)]
    else:
        raise ValueError(expr)
    return "".join(o)


# --- ornament -----------------------------------------------------------------

def tulip(x, y, s=1.0, fill=RED, stroke=GOLD, sw=None, rot=0):
    """Lälä tulip from the brand carpet (path in a ~28x24 box, base at y)."""
    sw = 1.5 / s if sw is None else sw
    d = "M0 6 C -12 6 -14 -10 -8 -16 C -6 -8 -3 -10 0 -18 C 3 -10 6 -8 8 -16 C 14 -10 12 6 0 6 Z"
    return (f'<path d="{d}" transform="translate({x},{y}) rotate({rot}) scale({s})" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>')


def tulip_sprig(x, y, s=1.0, rot=0, fill=RED, leaf=GREEN, stroke=INK):
    """Tulip on a stem with two curling islimi leaves."""
    sw = 2.2
    body = (f'<path d="M0,40 C0,24 0,14 0,4" fill="none" stroke="{leaf}" stroke-width="4" stroke-linecap="round"/>'
            f'<path d="M0,34 C-18,30 -26,16 -22,6 C-14,14 -8,22 0,30Z" fill="{leaf}" stroke="{stroke}" stroke-width="{sw}"/>'
            f'<path d="M0,30 C16,28 24,16 20,6 C14,14 8,20 0,26Z" fill="{leaf}" stroke="{stroke}" stroke-width="{sw}"/>'
            f'<path d="M0 6 C -12 6 -14 -10 -8 -16 C -6 -8 -3 -10 0 -18 C 3 -10 6 -8 8 -16 C 14 -10 12 6 0 6 Z" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>')
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">{body}</g>'


def tamga(x, y, s=1.0, color=GOLD, w=3):
    return (f'<g transform="translate({x},{y}) scale({s})" stroke="{color}" stroke-width="{w}" fill="none" stroke-linecap="round">'
            f'<path d="M0 -20 V 16"/><path d="M-14 -8 Q0 -20 14 -8"/><path d="M-12 12 H 12"/></g>')


def islimi_band(x0, y, x1, amp=14, period=120, color=GOLD, w=4, leaf=GOLD, flowers=RED):
    """Horizontal islimi vine: sine scroll with curled leaves and small tulips."""
    pts = []
    n = max(2, int((x1 - x0) / period))
    per = (x1 - x0) / n
    d = f"M{x0},{y}"
    out = []
    for i in range(n):
        a = x0 + i * per
        d += f" C{a+per*0.25},{y-amp*2} {a+per*0.25},{y-amp*2} {a+per*0.5},{y} S{a+per*0.75},{y+amp*2} {a+per},{y}"
        # curls
        out.append(line(f"M{a+per*0.25},{y-amp*1.45} q{per*0.08},{-amp*1.2} {per*0.17},{-amp*0.3} q{-per*0.04},{amp*0.5} {-per*0.1},{amp*0.1}", w * 0.7, leaf))
        out.append(line(f"M{a+per*0.75},{y+amp*1.45} q{-per*0.08},{amp*1.2} {-per*0.17},{amp*0.3} q{per*0.04},{-amp*0.5} {per*0.1},{-amp*0.1}", w * 0.7, leaf))
        out.append(tulip(a + per * 0.5, y - amp * 0.4, amp / 16, flowers, GOLD_L, 1.2))
        pts.append(a)
    return line(d, w, color) + "".join(out)


def tiubeteika(cx, yb, w, color=GREEN_D, band=GOLD, tilt=0, top=None, orn=GOLD):
    """Tatar skullcap. (cx, yb) = centre of the bottom edge; w = width."""
    h = w * 0.33
    i = w * 0.06
    x0, x1 = cx - w / 2, cx + w / 2
    top = top or color
    sw = max(3, w * 0.045)
    d = (f"M{x0},{yb} L{x0+i},{yb-h} C{x0+i},{yb-h-w*0.2} {x1-i},{yb-h-w*0.2} {x1-i},{yb-h} L{x1},{yb} "
         f"Q{cx},{yb+w*0.13} {x0},{yb}Z")
    o = [f'<path d="{d}" {st(color, sw)}/>']
    # side panels (darker every other)
    for k in (-0.25, 0.25):
        px = cx + k * w
        o.append(line(f"M{px},{yb+w*0.05 - abs(k)*w*0.04} L{px*0.96+cx*0.04 - (cx-px)*0.06},{yb-h-w*0.02}", sw * 0.45, orn, 'opacity="0.9"'))
    # embroidery: tulips on the sides
    for k in (-0.37, -0.125, 0.125, 0.37):
        tx, ty = cx + k * w, yb - h * 0.30 + abs(k) * w * 0.02
        o.append(line(f"M{tx-w*0.07},{ty+w*0.01} q{w*0.035},{-w*0.06} {w*0.07},{-w*0.01}", sw * 0.35, orn))
        o.append(tulip(tx, ty - w * 0.01, w / 210, RED if color != RED else GOLD_L, orn, 1.0))
        o.append(f'<circle cx="{cx + (k + 0.125) * w}" cy="{yb - h * 0.62}" r="{w*0.012}" fill="{orn}"/>')
    # top rosette
    o.append(f'<ellipse cx="{cx}" cy="{yb-h-w*0.02}" rx="{w*0.38}" ry="{w*0.055}" fill="none" stroke="{orn}" stroke-width="{sw*0.5}" stroke-dasharray="{sw*0.6} {sw*0.9}"/>')
    # band
    o.append(f'<path d="M{x0+sw*0.4},{yb-w*0.035} Q{cx},{yb+w*0.10} {x1-sw*0.4},{yb-w*0.035}" fill="none" stroke="{band}" stroke-width="{w*0.065}" stroke-linecap="round"/>')
    o.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>')
    inner = "".join(o)
    return f'<g transform="rotate({tilt} {cx} {yb})">{inner}</g>' if tilt else inner


def steam(x, y, s=1.0, color="#ffffff", op=0.85, n=3, seed=0):
    rnd = random.Random(seed)
    o = []
    for k in range(n):
        dx = (k - (n - 1) / 2) * 22 * s
        a = rnd.uniform(-6, 6)
        o.append(line(f"M{x+dx},{y} q{-14*s},{-20*s} 0,{-40*s} q{14*s},{-20*s} {a*s},{-42*s}", 9 * s, color, f'opacity="{op}"'))
    return "".join(o)


def puff(x, y, r, fill="#ffffff", op=0.9, outline=False):
    """Cloud/steam puff made of circles."""
    circles = [(0, 0, 1), (-0.9, 0.25, 0.7), (0.9, 0.2, 0.75), (-0.4, -0.45, 0.65), (0.45, -0.4, 0.6)]
    o = []
    for dx, dy, rr in circles:
        o.append(f'<circle cx="{x+dx*r:.1f}" cy="{y+dy*r:.1f}" r="{rr*r:.1f}" fill="{fill}"/>')
    inner = "".join(o)
    if outline:
        ol = "".join(f'<circle cx="{x+dx*r:.1f}" cy="{y+dy*r:.1f}" r="{rr*r:.1f}" fill="none" stroke="{INK}" stroke-width="{OW}"/>' for dx, dy, rr in circles)
        return f'<g opacity="{op}">{ol}{inner}</g>'
    return f'<g opacity="{op}">{inner}</g>'


def snowflake(x, y, r, color="#ffffff", op=0.9):
    o = []
    for k in range(3):
        a = math.radians(k * 60)
        dx, dy = math.cos(a) * r, math.sin(a) * r
        o.append(f"M{x-dx:.1f},{y-dy:.1f} L{x+dx:.1f},{y+dy:.1f}")
    return f'<path d="{" ".join(o)}" stroke="{color}" stroke-width="{max(1.5, r*0.22):.1f}" stroke-linecap="round" opacity="{op}"/>'


def rose(x, y, r, petal="#e8305a", dark="#a3123a", leaf=GREEN):
    """Greeting-card rose (spiral petals) with two leaves."""
    o = [f'<path d="M{x-r*0.4},{y+r*0.6} Q{x-r*1.6},{y+r*1.0} {x-r*1.8},{y+r*0.2} Q{x-r*1.0},{y+r*0.1} {x-r*0.4},{y+r*0.6}Z" {st(leaf, r*0.08)}/>',
         f'<path d="M{x+r*0.4},{y+r*0.6} Q{x+r*1.6},{y+r*1.1} {x+r*1.9},{y+r*0.3} Q{x+r*1.0},{y+r*0.1} {x+r*0.4},{y+r*0.6}Z" {st(leaf, r*0.08)}/>',
         f'<circle cx="{x}" cy="{y}" r="{r}" {st(petal, r*0.08)}/>',
         line(f"M{x-r*0.75},{y+r*0.1} Q{x-r*0.6},{y+r*0.8} {x},{y+r*0.75} Q{x+r*0.7},{y+r*0.7} {x+r*0.75},{y}", r * 0.09, dark),
         line(f"M{x-r*0.5},{y-r*0.1} Q{x-r*0.45},{y+r*0.45} {x+r*0.05},{y+r*0.45} Q{x+r*0.5},{y+r*0.4} {x+r*0.45},{y-r*0.15}", r * 0.09, dark),
         line(f"M{x-r*0.2},{y-r*0.25} Q{x-r*0.3},{y+r*0.15} {x+r*0.1},{y+r*0.1} Q{x+r*0.3},{y-r*0.05} {x+r*0.15},{y-r*0.3} Q{x},{y-r*0.45} {x-r*0.25},{y-r*0.3}", r * 0.09, dark),
         f'<ellipse cx="{x-r*0.35}" cy="{y-r*0.55}" rx="{r*0.22}" ry="{r*0.1}" fill="#fff" opacity="0.6" transform="rotate(-25 {x-r*0.35} {y-r*0.55})"/>']
    return "".join(o)


def text(x, y, s, size, fill=INK, family="Nunito", weight="900", anchor="middle",
         stroke=None, sw=0, extra="", style=""):
    from xml.sax.saxutils import escape
    stroke_attr = (f' stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" paint-order="stroke fill"'
                   if stroke else "")
    st_ = f' font-style="{style}"' if style else ""
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}"{st_} '
            f'text-anchor="{anchor}" fill="{fill}"{stroke_attr} {extra}>{escape(s)}</text>')


def svg_doc(w, h, body, defs="", vb=None):
    vb = vb or f"0 0 {w} {h}"
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'width="{w}" height="{h}" viewBox="{vb}"><defs>{defs}</defs>{body}</svg>')
