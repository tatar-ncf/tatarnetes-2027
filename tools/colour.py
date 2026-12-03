"""Small OKLab/OKLCH and WCAG helpers for the theme generator (no dependencies)."""
import math


def hex_to_rgba(h):
    h = h.lstrip('#')
    a = int(h[6:8], 16) if len(h) == 8 else 255
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (a,)


def rgba_to_hex(r, g, b, a=255):
    s = '#%02x%02x%02x' % (r, g, b)
    return s if a == 255 else s + '%02x' % a


def _lin(c):
    c /= 255
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def _gam(c):
    c = c * 12.92 if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055
    return max(0, min(255, round(c * 255)))


def rgb_to_oklch(r, g, b):
    r, g, b = _lin(r), _lin(g), _lin(b)
    l = (0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b) ** (1 / 3)
    m = (0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b) ** (1 / 3)
    s = (0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b) ** (1 / 3)
    L = 0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s
    A = 1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s
    B = 0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s
    return L, math.hypot(A, B), math.degrees(math.atan2(B, A)) % 360


def _oklch_to_linear(L, C, H):
    A, B = C * math.cos(math.radians(H)), C * math.sin(math.radians(H))
    l = (L + 0.3963377774 * A + 0.2158037573 * B) ** 3
    m = (L - 0.1055613458 * A - 0.0638541728 * B) ** 3
    s = (L - 0.0894841775 * A - 1.2914855480 * B) ** 3
    return (4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
            -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
            -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s)


def oklch_to_rgb(L, C, H):
    # Reduce chroma until the colour fits sRGB instead of clipping channels.
    for _ in range(40):
        rgb = _oklch_to_linear(L, C, H)
        if all(-1e-4 <= c <= 1.0001 for c in rgb):
            break
        C *= 0.95
    return tuple(_gam(max(0.0, min(1.0, c))) for c in rgb)


def oklch(L, C, H):
    return rgba_to_hex(*oklch_to_rgb(L, C, H))


def hex_oklch(h):
    r, g, b, _ = hex_to_rgba(h)
    return rgb_to_oklch(r, g, b)


def blend(fg, bg):
    """Composite fg (may carry alpha) over opaque bg; returns #rrggbb."""
    r, g, b, a = hex_to_rgba(fg)
    R, G, B, _ = hex_to_rgba(bg)
    k = a / 255
    return rgba_to_hex(*(round(x * k + y * (1 - k)) for x, y in ((r, R), (g, G), (b, B))))


def luminance(h):
    r, g, b, _ = hex_to_rgba(h)
    return 0.2126 * _lin(r) + 0.7152 * _lin(g) + 0.0722 * _lin(b)


def contrast(a, b):
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def delta_e(a, b):
    """OKLab distance; about 0.02 is a just-visible difference."""
    L1, C1, H1 = hex_oklch(a)
    L2, C2, H2 = hex_oklch(b)
    a1, b1 = C1 * math.cos(math.radians(H1)), C1 * math.sin(math.radians(H1))
    a2, b2 = C2 * math.cos(math.radians(H2)), C2 * math.sin(math.radians(H2))
    return math.dist((L1, a1, b1), (L2, a2, b2))
