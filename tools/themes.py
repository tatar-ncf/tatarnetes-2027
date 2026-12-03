#!/usr/bin/env python3
"""Build the Telegram themes of the pack: Ковёр, Ичиги and Катык.

Each theme starts from one of Telegram's own built-in palettes, so every key
keeps a value designed by Telegram; the generator re-tints those palettes in
OKLCH and then sets the colours that give the theme its identity.

Bases (tools/telegram-base, refreshed by tools/fetch_telegram_bases.py,
retrieved 2026-12-02):
  * Desktop day: desktop-app/lib_ui ui/colors.palette (Telegram Classic);
  * Desktop night: telegramdesktop/tdesktop Telegram/Resources/night.tdesktop-theme;
  * Android day: defaults compiled into DrKLO/Telegram ThemeColors.java (Classic);
  * Android night: DrKLO/Telegram TMessagesProj/src/main/assets/night.attheme.

Desktop files are ZIPs with colors.tdesktop-theme and background.jpg;
Android files list key=signed ARGB lines, then WPS, a JPEG and WPE.
"""
from pathlib import Path
import io
import math
import re
import subprocess
import sys
import tempfile
import zipfile

try:
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
except ImportError:
    raise SystemExit("Pillow required: run .venv/bin/python tools/themes.py")

sys.path.insert(0, str(Path(__file__).resolve().parent))
from colour import (hex_to_rgba, rgba_to_hex, rgb_to_oklch, oklch_to_rgb, oklch,  # noqa: E402
                    hex_oklch, blend)

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'out'
BASE = Path(__file__).resolve().parent / 'telegram-base'
PATTERN_SVG = OUT / 'backgrounds/svg/pattern.svg'

# Keys whose colours carry meaning of their own (peer names, charts, call UI,
# premium gradients): they keep Telegram's values unless overridden below.
PROTECTED = re.compile(r'^(historyPeer\d|statisticsChart|statisticChart|settingsIconBg|groupCall|call[A-Z]|'
                       r'premium|credits|starGift|mediaview|wallet|botKb(Danger|Success)|chat_wallpaper|'
                       r'avatar_background(Red|Orange|Violet|Green|Cyan|Blue|Pink)|'
                       r'avatar_background2(Red|Orange|Violet|Green|Cyan|Blue|Pink)|'
                       r'avatar_nameInMessage|calls_|voipgroup|code_)')


def tint(spec):
    """Return a function mapping Telegram's blue family into the theme's hues."""
    def fn(h):
        r, g, b, a = hex_to_rgba(h)
        L, C, H = rgb_to_oklch(r, g, b)
        if C < 0.012:                       # true greys: optional warm/cool cast
            nh, nc = spec['neutral_hue'], C + spec.get('grey_cast', 0.0) * min(1, (1 - L) * 1.4)
            if spec.get('grey_cast', 0) == 0:
                return h
            return rgba_to_hex(*oklch_to_rgb(L, nc, nh), a)
        # Telegram's blues sit at hue 230-260 in OKLCH; fade the shift out at the edges.
        d = (H - 245 + 180) % 360 - 180
        w = 1 if abs(d) <= 35 else max(0.0, 1 - (abs(d) - 35) / 20)
        if w == 0:
            return h
        accent = C >= spec['accent_from']
        th = spec['accent_hue'] if accent else spec['neutral_hue']
        tc = C * (spec['accent_chroma'] if accent else spec['neutral_chroma'])
        tl = L + (spec.get('accent_lift', 0) if accent else spec.get('neutral_lift', 0))
        nh = (H + w * ((th - H + 180) % 360 - 180)) % 360
        return rgba_to_hex(*oklch_to_rgb(tl, C + w * (tc - C), nh), a)
    return fn


THEMES = {
    'kover': dict(
        name='Ковёр', base='night',
        neutral_hue=168, neutral_chroma=0.85, accent_hue=166, accent_chroma=1.0, accent_from=0.06,
        chat=('#12221e', '#0b1714', '#0e1d1a'), stroke=0.075,
        sem=dict(panel='#17211f', panel2='#1d2926', hover='#222f2c', chat_ink='#0e1a17',
                 in_bg='#1e2b28', out_bg='#235a4a', text='#f2f5f4', sub='#7f938d',
                 accent='#2fa37d', accent_text='#5fd4a6', on_accent='#ffffff',
                 out_meta='#8cc8b0', out_check='#7fe0b6', out_bar='#7fe0b6', in_meta='#73867f',
                 active='#235a4a', gold='#e5b85b', service='#2b4a41b8', red='#ef6f71'),
    ),
    'ichigi': dict(
        name='Ичиги', base='night',
        neutral_hue=12, neutral_chroma=1.0, accent_hue=192, accent_chroma=1.0, accent_from=0.06,
        chat=('#2b171d', '#190b10', '#221117'), stroke=0.075,
        sem=dict(panel='#23171b', panel2='#2c1d22', hover='#33242a', chat_ink='#1b1013',
                 in_bg='#35232a', out_bg='#1d4f4f', text='#f6f1f0', sub='#9a8589',
                 accent='#1d928e', accent_text='#5fd6cf', on_accent='#ffffff',
                 out_meta='#8ec5c1', out_check='#74e0d6', out_bar='#74e0d6', in_meta='#8a7579',
                 active='#1d4f4f', gold='#e9bd62', service='#4a2c35b8', red='#f27474'),
    ),
    'katyk': dict(
        name='Катык', base='day',
        neutral_hue=95, grey_cast=0.0, neutral_chroma=1.0, accent_hue=152, accent_chroma=0.95,
        accent_from=0.0, accent_lift=-0.04,
        chat=('#f3ebd3', '#e8ddbd', '#efe5c9'), stroke=-0.07,
        sem=dict(panel='#ffffff', panel2='#f4f4f2', hover='#f2f2ef', chat_ink='#efe7cf',
                 in_bg='#ffffff', out_bg='#e2f7cc', text='#111111', sub='#8a8f8b',
                 accent='#1f8a4c', accent_text='#13743a', on_accent='#ffffff',
                 out_meta='#4a8a45', out_check='#2f8a3c', out_bar='#3a9a46', in_meta='#858d87',
                 active='#1b7d44', gold='#b8860b', service='#574622c4', red='#d14e4e'),
    ),
}


# --------------------------------------------------------------- Desktop ---

def parse_desktop(path):
    """Ordered key -> (value, fallback key or None) from a palette/theme file."""
    out = {}
    for line in path.read_text().splitlines():
        line = line.split('//')[0].strip()
        m = re.match(r'^(\w+)\s*:\s*([^;]+);', line)
        if not m:
            continue
        value, _, fallback = (s.strip() for s in m[2].partition('|'))
        out[m[1]] = (value, fallback or None)
    return out


PALETTE = parse_desktop(BASE / 'colors.palette')
DESKTOP_KEYS = list(PALETTE)


def desktop_base(kind):
    """Telegram's palette for kind, as tdesktop sees it after loading the theme."""
    if kind == 'day':
        return {k: v for k, (v, _) in PALETTE.items()}
    theme = parse_desktop(BASE / 'night.tdesktop-colors')
    flat = {k: v for k, (v, _) in theme.items()}
    result = {}
    for key, (value, fallback) in PALETTE.items():
        if key in flat:
            result[key] = flat[key]
        elif fallback:
            result[key] = fallback          # tdesktop copies the theme's fallback key
        else:
            result[key] = value
    # Night references keys missing from the palette (old names): resolve them.
    for key, value in result.items():
        seen = set()
        while not value.startswith('#') and value not in PALETTE and value in flat and value not in seen:
            seen.add(value)
            value = flat[value]
        result[key] = value
    return result


def resolve(palette):
    def get(key, depth=0):
        v = palette[key]
        return v if v.startswith('#') else get(v, depth + 1)
    return {k: get(k) for k in palette}


def desktop(t):
    fn = tint(t)
    p = {}
    for key, value in desktop_base(t['base']).items():
        p[key] = fn(value) if value.startswith('#') and not PROTECTED.match(key) else value
    s = t['sem']
    dark = t['base'] == 'night'

    def put(names, colour):
        for k in names.split():
            p[k] = colour
    put('windowBg', s['panel'])
    put('titleBg titleBgActive', s['panel2'] if dark else '#f1f1ef')
    put('windowBgOver dialogsBgOver menuBgOver lightButtonBgOver', s['hover'])
    put('windowFg historyTextInFg historyTextOutFg dialogsNameFg', s['text'])
    put('windowBoldFg', s['text'] if dark else '#222222')
    put('windowSubTextFg dialogsTextFg dialogsDateFg placeholderFg', s['sub'])
    put('windowBgActive activeButtonBg dialogsUnreadBg historyToDownBgOver sideBarBadgeBg', s['accent'])
    put('windowFgActive activeButtonFg dialogsUnreadFg', s['on_accent'])
    put('windowActiveTextFg historyLinkInFg lightButtonFg msgInServiceFg dialogsTextFgService '
        'historyComposeIconFgOver activeLineFg checkboxFg', s['accent_text'])
    put('dialogsBgActive', s['active'])
    put('topBarBg historyComposeAreaBg dialogsBg', s['panel'])
    put('msgInBg', s['in_bg'])
    put('msgOutBg', s['out_bg'])
    put('msgInDateFg', s['in_meta'])
    put('msgOutDateFg mediaOutFg msgOutDateFgSelected', s['out_meta'])
    put('historyOutIconFg historyOutIconFgSelected msgOutReplyBarColor msgOutServiceFg '
        'msgOutServiceFgSelected historyFileOutIconFg', s['out_check'])
    put('historyLinkOutFg', s['out_check'] if dark else s['accent_text'])
    put('msgServiceBg', s['service'])
    put('msgServiceFg', '#ffffff')
    put('dialogsSentIconFg', s['accent_text'])
    put('dialogsVerifiedIconBg profileVerifiedCheckBg', s['gold'])
    put('premiumButtonBg1 premiumIconBg1 stickerPanPremium1 stickerPanPremium2', s['gold'])
    put('historyPeerSavedMessagesBg historyPeerSavedMessagesBg2', s['accent'])
    put('attentionButtonFg attentionButtonFgOver activeLineFgError', s['red'])
    if not dark:
        put('historyPeer2NameFg', '#2f8a26')
        put('historyPeer3NameFg', '#b5650f')
        put('msgOutReplyBarColor', s['out_bar'])
        put('msgOutBgSelected', '#cdebb8')
        put('msgInShadow', '#748ea229')
        put('msgOutShadow', '#3ac3461d')
        put('dialogsUnreadBgMuted', '#bbbbbb')
    else:
        put('msgInShadow msgOutShadow', '#00000000')
    # Name colours: Telegram's own set, lifted for dark bubbles where needed.
    unknown = set(p) - set(DESKTOP_KEYS)
    if unknown:
        raise ValueError(f'Unknown Desktop keys: {sorted(unknown)}')
    return p


def desktop_text(p):
    """Serialise in palette order; references must point to earlier keys."""
    flat = resolve(p)
    seen, lines = set(), []
    for key in DESKTOP_KEYS:
        v = p[key]
        if not v.startswith('#') and v not in seen:
            v = flat[key]
        lines.append(f'{key}: {v.lower() if v.startswith("#") else v};')
        seen.add(key)
    return '\n'.join(lines) + '\n'


# --------------------------------------------------------------- Android ---

ANDROID_KEYS = set((BASE / 'android-keys.txt').read_text().split())


def parse_attheme(path):
    out = {}
    for line in path.read_text().splitlines():
        if '=' in line:
            k, v = line.split('=', 1)
            v = v.strip()
            if v.startswith('#'):          # Android also accepts #AARRGGBB
                u = int(v[1:], 16) if len(v) == 9 else 0xff000000 | int(v[1:], 16)
                v = u - (1 << 32) if u >= 1 << 31 else u
            out[k.strip()] = int(v)
    return out


def argb_hex(v):
    v &= 0xffffffff
    return rgba_to_hex((v >> 16) & 255, (v >> 8) & 255, v & 255, v >> 24)


def hex_argb(h):
    r, g, b, a = hex_to_rgba(h)
    v = (a << 24) | (r << 16) | (g << 8) | b
    return v - (1 << 32) if v >= 1 << 31 else v


def android(t):
    fn = tint(t)
    base = parse_attheme(BASE / ('night.attheme' if t['base'] == 'night' else 'classic.attheme'))
    p = {}
    for key, v in base.items():
        if key not in ANDROID_KEYS or key.startswith('chat_wallpaper') or key == 'wallpaperFileOffset':
            continue
        p[key] = argb_hex(v) if PROTECTED.match(key) else fn(argb_hex(v))
    s = t['sem']
    dark = t['base'] == 'night'

    def put(names, colour):
        for k in names.split():
            p[k] = colour
    put('windowBackgroundWhite chat_messagePanelBackground chats_menuBackground '
        'dialogBackground', s['panel'])
    put('actionBarDefault actionBarDefaultArchived', s['panel2'] if dark else s['panel'])
    put('windowBackgroundGray', '#0c1311' if t is THEMES['kover'] else ('#140b0d' if dark else '#f0f0ee'))
    put('actionBarDefaultTitle actionBarDefaultIcon windowBackgroundWhiteBlackText chats_name '
        'chat_messageTextIn chat_messageTextOut chat_messagePanelText', s['text'])
    put('actionBarDefaultSubtitle chats_message chats_date windowBackgroundWhiteGrayText '
        'windowBackgroundWhiteGrayText2 chat_messagePanelHint', s['sub'])
    put('chat_inBubble', s['in_bg'])
    put('chat_outBubble', s['out_bg'])
    put('chat_inTimeText', s['in_meta'])
    put('chat_outTimeText chat_outViews', s['out_meta'])
    put('chat_outSentCheck chat_outSentCheckRead chat_outSentClock chat_outReplyLine '
        'chat_outReplyNameText chat_outSentCheckSelected chat_outSentCheckReadSelected', s['out_check'])
    put('chat_messageLinkIn windowBackgroundWhiteLinkText windowBackgroundWhiteBlueText '
        'windowBackgroundWhiteBlueHeader chat_inReplyLine chat_inReplyNameText actionBarTabActiveText',
        s['accent_text'])
    put('chat_messageLinkOut', s['out_check'] if dark else s['accent_text'])
    put('chats_actionBackground chats_unreadCounter switchTrackChecked checkboxSquareBackground '
        'radioBackgroundChecked chat_messagePanelSend chats_sentCheck chats_sentReadCheck '
        'dialogFloatingButton featuredStickers_addButton', s['accent'])
    put('chats_actionIcon chats_unreadCounterText featuredStickers_buttonText', s['on_accent'])
    put('chat_serviceBackground', s['service'])
    put('chat_serviceText', '#ffffff')
    put('chats_verifiedBackground', s['gold'])
    put('avatar_backgroundSaved avatar_background2Saved', s['accent'])
    if not dark:
        put('actionBarDefaultTitle actionBarDefaultIcon', '#1a1d21')
        put('chat_outBubbleSelected', '#cdebb8')
    # Without chat_wallpaper=0 Android would ignore the embedded WPS image.
    p['chat_wallpaper'] = '#00000000'
    bad = set(p) - ANDROID_KEYS
    if bad:
        raise ValueError(f'Unknown Android keys: {sorted(bad)}')
    return p


# ------------------------------------------------------------ Background ---

def gradient(size, colours):
    """Smooth diagonal three-stop gradient with a little noise against banding."""
    w, h = size
    small = Image.new('RGB', (64, 64))
    stops = [hex_to_rgba(c)[:3] for c in colours]
    px = small.load()
    for y in range(64):
        for x in range(64):
            u = (x / 63 * 0.45 + y / 63 * 0.55)
            if u < 0.5:
                a, b, k = stops[0], stops[2], u / 0.5
            else:
                a, b, k = stops[2], stops[1], (u - 0.5) / 0.5
            k = k * k * (3 - 2 * k)
            px[x, y] = tuple(round(a[i] + (b[i] - a[i]) * k) for i in range(3))
    img = small.resize(size, Image.Resampling.BICUBIC)
    noise = Image.effect_noise(size, 3).convert('L')
    return Image.blend(img, Image.merge('RGB', (noise,) * 3), 0.012)


def doodles(px, stroke):
    """Render the seamless doodle tile as an alpha mask px wide."""
    svg = PATTERN_SVG.read_text()
    svg = svg.replace('stroke-width: 5.2px', f'stroke-width: {stroke:.2f}px')
    with tempfile.TemporaryDirectory() as tmp:
        src, png = Path(tmp) / 'p.svg', Path(tmp) / 'p.png'
        src.write_text(svg)
        subprocess.run(['rsvg-convert', '-w', str(px), '-h', str(px), '-o', str(png), str(src)], check=True)
        with Image.open(png) as im:
            return im.convert('RGBA').getchannel('A')


def wallpaper(t, size, tile_px, stroke):
    bg = gradient(size, t['chat'])
    mask = doodles(tile_px, stroke)
    full = Image.new('L', size)
    for y in range(0, size[1], tile_px):
        for x in range(0, size[0], tile_px):
            full.paste(mask, (x, y))
    # Strokes shift lightness by a few percent: visible texture, never noise.
    L, C, H = hex_oklch(t['chat'][2])
    ink = oklch(L + t['stroke'], C * 0.9, H)
    layer = Image.new('RGB', size, ink)
    return Image.composite(layer, bg, full)


# --------------------------------------------------------------- Preview ---

FONT = ROOT / 'fonts/ptsans/PT_Sans-Web-Regular.ttf'
BOLD = ROOT / 'fonts/ptsans/PT_Sans-Web-Bold.ttf'
_fonts = {}


def font(size, bold=False):
    key = (size, bold)
    if key not in _fonts:
        _fonts[key] = ImageFont.truetype(str(BOLD if bold else FONT), size)
    return _fonts[key]


def preview(t, colours, bg_image):
    """Desktop-like mock: chat list and an open group chat, drawn at 2x."""
    S = 2
    W, H = 1040, 700
    c = lambda k: colours[k]  # noqa: E731
    flat = lambda k, under: blend(colours[k], under)  # noqa: E731
    im = Image.new('RGB', (W * S, H * S), c('windowBg'))
    d = ImageDraw.Draw(im)
    left = 320
    head = 54
    compose = 54

    def R(x0, y0, x1, y1):
        return (round(x0 * S), round(y0 * S), round(x1 * S), round(y1 * S))

    def text(x, y, s, size, colour, bold=False, anchor='la'):
        d.text((x * S, y * S), s, font=font(size * S, bold), fill=colour, anchor=anchor)

    def width(s, size, bold=False):
        return d.textlength(s, font=font(size * S, bold)) / S

    def avatar(cx, cy, r, n, initials):
        top, bottom = c(f'historyPeer{n}UserpicBg'), c(f'historyPeer{n}UserpicBg2')
        g = Image.new('RGB', (1, 2))
        g.putpixel((0, 0), hex_to_rgba(top)[:3])
        g.putpixel((0, 1), hex_to_rgba(bottom)[:3])
        g = g.resize((round(2 * r * S), round(2 * r * S)), Image.Resampling.BILINEAR)
        m = Image.new('L', g.size)
        ImageDraw.Draw(m).ellipse((0, 0, g.size[0] - 1, g.size[1] - 1), fill=255)
        im.paste(g, (round((cx - r) * S), round((cy - r) * S)), m)
        text(cx, cy + 1, initials, r * 0.8, c('historyPeerUserpicFg'), True, 'mm')

    def checks(x, y, colour, double=True):
        for off in ((0, 4) if double else (4,)):
            pts = [(x + off, y + 5), (x + off + 3, y + 8), (x + off + 9, y + 1)]
            d.line([(px * S, py * S) for px, py in pts], fill=colour, width=round(1.6 * S), joint='curve')

    # Chat list --------------------------------------------------------------
    d.rectangle(R(0, 0, left, H), fill=c('dialogsBg'))
    for i in range(3):
        d.rounded_rectangle(R(18, 21 + i * 6, 36, 22.6 + i * 6), S, fill=c('menuIconFg'))
    d.rounded_rectangle(R(52, 12, left - 12, 42), 15 * S, fill=c('filterInputInactiveBg'))
    text(68, 27, 'Search', 14, c('placeholderFg'), anchor='lm')
    chats = [
        (1, 'ГЧ', 'Гаилә чаты', 'Әби: Яңа ел белән, балалар!', '00:03', ('unread', 2), True),
        (2, 'TS', 'Tatarnetes SIG Node', 'Rustem: kubelet пешә, 3/3 Ready', '23:58', ('unread', 12), False),
        (5, 'ӘН', 'Әни', 'Өчпочмаклар өстәлдә', '23:41', ('sent', None), False),
        (4, 'KU', 'Kubernetes Updates', 'v1.36 released: chaichain…', '22:10', ('muted', 3), False),
        (3, 'ДӘ', 'Дәү әти', 'Сабантуйга киләсеңме?', '21:07', ('none', None), False),
        (6, 'СБ', 'Сабантуй 2027', 'Alsu: билетлар сатуда', 'Thu', ('none', None), False),
        (7, 'EB', 'etcd backup bot', 'Snapshot 2027-01-01 OK', 'Wed', ('none', None), False),
        (8, 'ИЛ', 'Ильдар', 'Чәкчәк алып кил', 'Tue', ('sent', None), False),
    ]
    y = 54
    for n, ini, name, msg, time, badge, active in chats:
        rowbg = c('dialogsBgActive') if active else c('dialogsBg')
        d.rectangle(R(0, y, left, y + 62), fill=rowbg)
        sfx = 'Active' if active else ''
        avatar(36, y + 31, 23, n, ini)
        text(68, y + 11, name, 14.5, c('dialogsNameFg' + sfx), True)
        text(left - 14, y + 13, time, 12.5, c('dialogsDateFg' + sfx), anchor='ra')
        if ':' in msg and n in (1, 2, 6):
            who, rest = msg.split(':', 1)
            text(68, y + 35, who + ':', 14, c('dialogsTextFgService' + sfx))
            text(68 + width(who + ':', 14), y + 35, rest, 14, c('dialogsTextFg' + sfx))
        else:
            text(68, y + 35, msg, 14, c('dialogsTextFg' + sfx))
        kind, value = badge
        if kind in ('unread', 'muted'):
            label = str(value)
            bw = max(22, width(label, 12.5, True) + 14)
            bgk = 'dialogsUnreadBg' + ('Muted' if kind == 'muted' else '') + sfx
            d.rounded_rectangle(R(left - 14 - bw, y + 34, left - 14, y + 56), 11 * S, fill=c(bgk))
            text(left - 14 - bw / 2, y + 45.5, label, 12.5, c('dialogsUnreadFg' + sfx), True, 'mm')
        elif kind == 'sent':
            checks(left - 14 - width(time, 12.5) - 18, y + 14, c('dialogsSentIconFg' + sfx))
        y += 62
    d.rectangle(R(left, 0, left + 1, H), fill=blend(c('shadowFg'), c('windowBg')))

    # Chat area --------------------------------------------------------------
    cx0, cy0, cy1 = left + 1, head, H - compose
    area = (round(cx0 * S), round(cy0 * S), W * S, round(cy1 * S))
    aw, ah = area[2] - area[0], area[3] - area[1]
    iw, ih = bg_image.size
    k = max(aw / iw, ah / ih)
    scaled = bg_image.resize((math.ceil(iw * k), math.ceil(ih * k)), Image.Resampling.LANCZOS)
    ox, oy = (scaled.size[0] - aw) // 2, (scaled.size[1] - ah) // 2
    im.paste(scaled.crop((ox, oy, ox + aw, oy + ah)), area[:2])
    under = c('msgInBg')

    d.rectangle(R(cx0, 0, W, head), fill=c('topBarBg'))
    text(cx0 + 18, 10, 'Гаилә чаты', 15, c('dialogsNameFg'), True)
    text(cx0 + 18, 31, '6 members, 3 online', 13.5, c('windowSubTextFg'))
    for i, ix in enumerate((W - 96,)):
        d.ellipse(R(ix, 20, ix + 12, 32), outline=c('menuIconFg'), width=round(1.8 * S))
    d.line(R(W - 85.5, 30.5, W - 80, 36), fill=c('menuIconFg'), width=round(1.8 * S))
    for i in range(3):
        d.ellipse(R(W - 26, 20 + i * 6, W - 23, 23 + i * 6), fill=c('menuIconFg'))
    d.rectangle(R(cx0, head, W, head + 1), fill=blend(c('shadowFg'), c('windowBg')))

    def pill(cy, s):
        w = width(s, 13, True) + 22
        mid = (cx0 + W) / 2
        bgc = blend(c('msgServiceBg'), avg)
        d.rounded_rectangle(R(mid - w / 2, cy, mid + w / 2, cy + 24), 12 * S, fill=bgc)
        text(mid, cy + 12, s, 13, c('msgServiceFg'), True, 'mm')

    avg = rgba_to_hex(*bg_image.resize((1, 1), Image.Resampling.BOX).getpixel((0, 0)))
    pill(cy0 + 14, 'January 1')

    def bubble(x, y, w, h, out, tail):
        fill = c('msgOutBg') if out else c('msgInBg')
        r = 15
        d.rounded_rectangle(R(x, y, x + w, y + h), r * S, fill=fill)
        if tail:
            if out:
                d.rectangle(R(x + w - r, y + h - r, x + w, y + h), fill=fill)
                d.polygon([(px * S, py * S) for px, py in
                           ((x + w - 2, y + h - 12), (x + w + 7, y + h), (x + w - 2, y + h))], fill=fill)
            else:
                d.rectangle(R(x, y + h - r, x + r, y + h), fill=fill)
                d.polygon([(px * S, py * S) for px, py in
                           ((x + 2, y + h - 12), (x - 7, y + h), (x + 2, y + h))], fill=fill)

    def message(y, out, lines, time, name=None, peer=1, tail=True, reply=None, link=None, ava=None):
        size = 14.5
        pad = 12
        meta_w = width(time, 12) + (22 if out else 0)
        body = [width(l, size) for l in lines]
        w = max(body + [width(name, 14, True) if name else 0,
                        (max(width(reply[0], 13.5, True), width(reply[1], 13.5)) + 22) if reply else 0])
        w = max(w, body[-1] + meta_w + 10) + 2 * pad
        h = 2 * 7 + 21 * len(lines) + (20 if name else 0) + (46 if reply else 0) + 2
        x = (W - 18 - w) if out else (cx0 + 58)
        bubble(x, y, w, h, out, tail)
        yy = y + 7
        if name:
            text(x + pad, yy, name, 14, c(f'historyPeer{peer}NameFg'), True)
            yy += 20
        if reply:
            rn, rt, rp = reply
            barc = c('msgOutReplyBarColor') if out else c(f'historyPeer{rp}NameFg')
            base = c('msgOutBg') if out else c('msgInBg')
            qbg = blend(barc + '1f', base)
            d.rounded_rectangle(R(x + pad - 2, yy + 2, x + w - pad + 2, yy + 42), 5 * S, fill=qbg)
            d.rounded_rectangle(R(x + pad - 2, yy + 2, x + pad + 1, yy + 42), 2 * S, fill=barc)
            text(x + pad + 8, yy + 5, rn, 13.5, c('msgOutServiceFg') if out else barc, True)
            text(x + pad + 8, yy + 23, rt, 13.5, c('historyTextOutFg') if out else c('historyTextInFg'))
            yy += 46
        for i, l in enumerate(lines):
            if link and link in l:
                pre = l.split(link)[0]
                text(x + pad, yy, pre, size, c('historyTextOutFg' if out else 'historyTextInFg'))
                lx = x + pad + width(pre, size)
                lc = c('historyLinkOutFg' if out else 'historyLinkInFg')
                text(lx, yy, link, size, lc)
                d.line(R(lx, yy + 18, lx + width(link, size), yy + 18), fill=lc, width=S)
            else:
                text(x + pad, yy, l, size, c('historyTextOutFg' if out else 'historyTextInFg'))
            yy += 21
        tx = x + w - pad - (20 if out else 0)
        text(tx, y + h - 8, time, 12, c('msgOutDateFg' if out else 'msgInDateFg'), anchor='rs')
        if out:
            checks(x + w - pad - 15, y + h - 17, c('historyOutIconFg'))
        if ava:
            avatar(cx0 + 30, y + h - 17, 17, peer, ava)
        return y + h

    y = cy0 + 52
    y = message(y, False, ['Яңа ел белән, балалар!', 'Чәй кайнар, өчпочмак әзер.'], '23:58',
                'Әби', 1, tail=True, ava='ӘБ') + 8
    y = message(y, False, ['Кузакларың сау булсын!', 'May your pods stay healthy:'
                           ' tatar.ncf/2027'], '23:59',
                'Дәү әти', 3, link='tatar.ncf/2027', ava='ДӘ') + 8
    y = message(y, True, ['Рәхмәт, әби! Чәй вакыты.', 'The kettle is ready, three replicas.'],
                '00:01', reply=('Әби', 'Чәй кайнар, өчпочмак әзер.', 1), tail=False) + 4
    y = message(y, True, ['Rolling update: бәлеш пешә.'], '00:02') + 8
    y = message(y, False, ['Barlıgı Running, ber dä CrashLoop yuk.'], '00:03', 'Әни', 5, ava='ӘН')

    # Compose bar -------------------------------------------------------------
    d.rectangle(R(cx0, cy1, W, H), fill=c('historyComposeAreaBg'))
    d.rectangle(R(cx0, cy1, W, cy1 + 1), fill=blend(c('shadowFg'), c('windowBg')))
    ic = c('historyComposeIconFg')
    clip = Image.new('RGBA', (28 * S, 28 * S))
    cd = ImageDraw.Draw(clip)
    cd.rounded_rectangle((9 * S, 2 * S, 19 * S, 26 * S), 5 * S, outline=ic, width=round(1.8 * S))
    cd.rounded_rectangle((12 * S, 7 * S, 16 * S, 21 * S), 2 * S, outline=ic, width=round(1.6 * S))
    cd.rectangle((9 * S, 2 * S, 14 * S, 13 * S), fill=(0, 0, 0, 0))
    clip = clip.rotate(-40, resample=Image.Resampling.BICUBIC)
    im.paste(clip, (round((cx0 + 12) * S), round((cy1 + 13) * S)), clip)
    text(cx0 + 52, cy1 + compose / 2, 'Write a message…', 14.5, c('historyComposeAreaFgService'), anchor='lm')
    d.ellipse(R(W - 84, cy1 + 16, W - 62, cy1 + 38), outline=ic, width=round(1.8 * S))
    d.ellipse(R(W - 77, cy1 + 23, W - 75, cy1 + 25), fill=ic)
    d.ellipse(R(W - 71, cy1 + 23, W - 69, cy1 + 25), fill=ic)
    sc = c('historySendIconFg')
    d.polygon([(px * S, py * S) for px, py in ((W - 40, cy1 + 16), (W - 16, cy1 + 27), (W - 40, cy1 + 38),
                                                (W - 36, cy1 + 27))], fill=sc)
    return im


# ------------------------------------------------------------------ Main ---

def build(slug, t, dest):
    p = desktop(t)
    colours = resolve(p)
    bg = wallpaper(t, (2048, 2048), 1024, 6.4)
    jpg = io.BytesIO()
    bg.save(jpg, format='JPEG', quality=88, optimize=True, progressive=True)
    dp = dest / (slug + '.tdesktop-theme')
    with zipfile.ZipFile(dp, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('colors.tdesktop-theme', desktop_text(p))
        z.writestr(zipfile.ZipInfo('background.jpg'), jpg.getvalue())
    a = android(t)
    phone = wallpaper(t, (1080, 2340), 1080, 7.2)
    pj = io.BytesIO()
    phone.save(pj, format='JPEG', quality=86, optimize=True, progressive=True)
    ap = dest / (slug + '.attheme')
    body = ''.join(f'{k}={hex_argb(v)}\n' for k, v in a.items())
    ap.write_bytes(body.encode() + b'WPS\n' + pj.getvalue() + b'\nWPE\n')
    pv = preview(t, colours, bg)
    pv.save(dest / f'preview-{slug}.png', optimize=True)
    return colours, a, pv


def main():
    from check_themes import check_all
    dest = OUT / 'themes'
    dest.mkdir(parents=True, exist_ok=True)
    previews = []
    for slug, t in THEMES.items():
        _, _, pv = build(slug, t, dest)
        previews.append(pv)
        print(f'{t["name"]} ({slug}) built')
    w, h = previews[0].size
    sheet = Image.new('RGB', (w // 2, h * 3 // 2))
    for n, pv in enumerate(previews):
        sheet.paste(pv.resize((w // 2, h // 2), Image.Resampling.LANCZOS), (0, n * h // 2))
    sheet.save(OUT / 'preview-themes.png', optimize=True)
    check_all(dest)


if __name__ == '__main__':
    main()
