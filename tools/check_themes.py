#!/usr/bin/env python3
"""Check the built Telegram themes: file format, key names and legibility.

Run after tools/themes.py (which calls it too):
    .venv/bin/python tools/check_themes.py
Exits non-zero on the first broken rule.
"""
from pathlib import Path
import io
import re
import sys
import zipfile

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from colour import contrast, delta_e, blend, rgba_to_hex  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
BASE = Path(__file__).resolve().parent / 'telegram-base'
SLUGS = ('kover', 'ichigi', 'katyk')


def palette_keys():
    keys = []
    for line in (BASE / 'colors.palette').read_text().splitlines():
        m = re.match(r'^(\w+)\s*:', line.split('//')[0].strip())
        if m:
            keys.append(m[1])
    return keys


def mean_colour(data):
    with Image.open(io.BytesIO(data)) as im:
        im.load()
        return rgba_to_hex(*im.convert('RGB').resize((1, 1), Image.Resampling.BOX).getpixel((0, 0)))


def read_desktop(path, keys):
    with zipfile.ZipFile(path) as z:
        assert z.testzip() is None, f'{path}: CRC error'
        names = set(z.namelist())
        assert names == {'colors.tdesktop-theme', 'background.jpg'}, f'{path}: members {names}'
        values = {}
        for line in z.read('colors.tdesktop-theme').decode().splitlines():
            m = re.fullmatch(r'(\w+): (#[0-9a-f]{6}(?:[0-9a-f]{2})?|\w+);', line)
            assert m, f'{path}: bad line {line!r}'
            k, v = m.groups()
            assert k in keys, f'{path}: {k} is not a Telegram Desktop palette key'
            assert k not in values, f'{path}: duplicate {k}'
            assert v.startswith('#') or v in values, f'{path}: {k} refers to {v}, not an earlier key'
            values[k] = v if v.startswith('#') else values[v]
        missing = set(keys) - values.keys()
        assert not missing, f'{path}: missing {sorted(missing)[:5]}'
        bg = z.read('background.jpg')
        with Image.open(io.BytesIO(bg)) as im:
            assert im.format == 'JPEG'
            im.verify()
    return values, mean_colour(bg)


def read_android(path, keys):
    data = path.read_bytes()
    header, sep, image = data.partition(b'WPS\n')
    assert sep and image.endswith(b'\nWPE\n'), f'{path}: WPS/WPE framing'
    values = {}
    for line in header.decode().splitlines():
        m = re.fullmatch(r'(\w+)=(-?\d+)', line)
        assert m, f'{path}: bad line {line!r}'
        k, v = m[1], int(m[2])
        assert k in keys, f'{path}: {k} is not an Android theme key'
        assert k not in values, f'{path}: duplicate {k}'
        assert -(1 << 31) <= v < (1 << 31), f'{path}: {k} out of range'
        u = v & 0xffffffff
        values[k] = rgba_to_hex((u >> 16) & 255, (u >> 8) & 255, u & 255, u >> 24)
    assert values.get('chat_wallpaper') == '#00000000', f'{path}: chat_wallpaper must be 0 to show WPS'
    jpg = image[:-5]
    with Image.open(io.BytesIO(jpg)) as im:
        assert im.format == 'JPEG'
        im.verify()
    return values, mean_colour(jpg)


def legibility(v, chat, prefix):
    """Return rows (label, measured, minimum) for one platform."""
    rows = []

    def need(label, fg, bg, minimum):
        rows.append((f'{prefix} {label}', contrast(blend(fg, bg), bg), minimum))
    return rows, need


def check_theme(desktop_path, android_path, dkeys, akeys):
    d, dchat = read_desktop(desktop_path, dkeys)
    a, achat = read_android(android_path, akeys)
    rows, need = legibility(d, dchat, 'desktop')
    need('text on incoming', d['historyTextInFg'], d['msgInBg'], 4.5)
    need('text on outgoing', d['historyTextOutFg'], d['msgOutBg'], 4.5)
    need('link on incoming', d['historyLinkInFg'], d['msgInBg'], 4.5)
    need('link on outgoing', d['historyLinkOutFg'], d['msgOutBg'], 4.5)
    need('time on incoming', d['msgInDateFg'], d['msgInBg'], 3)
    need('time on outgoing', d['msgOutDateFg'], d['msgOutBg'], 3)
    need('ticks on outgoing', d['historyOutIconFg'], d['msgOutBg'], 3)
    need('secondary text on panel', d['windowSubTextFg'], d['windowBg'], 3)
    need('text on panel', d['windowFg'], d['windowBg'], 4.5)
    need('active chat name', d['dialogsNameFgActive'], d['dialogsBgActive'], 4.5)
    need('badge count', d['dialogsUnreadFg'], d['dialogsUnreadBg'], 3)
    need('button label', d['activeButtonFg'], d['activeButtonBg'], 3)
    need('date pill', d['msgServiceFg'], blend(d['msgServiceBg'], dchat), 4.5)
    for n in range(1, 9):
        need(f'name colour {n} on incoming', d[f'historyPeer{n}NameFg'], d['msgInBg'], 3)
    rows2, need = legibility(a, achat, 'android')
    need('text on incoming', a['chat_messageTextIn'], a['chat_inBubble'], 4.5)
    need('text on outgoing', a['chat_messageTextOut'], a['chat_outBubble'], 4.5)
    need('link on incoming', a['chat_messageLinkIn'], a['chat_inBubble'], 4.5)
    need('link on outgoing', a['chat_messageLinkOut'], a['chat_outBubble'], 4.5)
    need('time on incoming', a['chat_inTimeText'], a['chat_inBubble'], 3)
    need('time on outgoing', a['chat_outTimeText'], a['chat_outBubble'], 3)
    need('secondary text', a['windowBackgroundWhiteGrayText2'], a['windowBackgroundWhite'], 3)
    rows += rows2
    distinct = [
        ('desktop outgoing vs incoming', delta_e(d['msgOutBg'], d['msgInBg']), 0.06),
        ('desktop incoming vs chat', delta_e(d['msgInBg'], dchat), 0.035),
        ('desktop outgoing vs chat', delta_e(d['msgOutBg'], dchat), 0.05),
        ('android outgoing vs incoming', delta_e(a['chat_outBubble'], a['chat_inBubble']), 0.06),
        ('android incoming vs chat', delta_e(a['chat_inBubble'], achat), 0.035),
    ]
    return rows, distinct


def check_all(folder=ROOT / 'out/themes'):
    dkeys = palette_keys()
    akeys = set((BASE / 'android-keys.txt').read_text().split())
    failed = []
    for slug in SLUGS:
        rows, distinct = check_theme(folder / f'{slug}.tdesktop-theme', folder / f'{slug}.attheme', dkeys, akeys)
        print(f'== {slug}')
        for label, value, minimum in rows:
            mark = 'ok ' if value >= minimum else 'LOW'
            print(f'  {mark} {label:38s} {value:5.2f}:1 (min {minimum})')
            if value < minimum:
                failed.append(f'{slug}: {label}')
        for label, value, minimum in distinct:
            mark = 'ok ' if value >= minimum else 'LOW'
            print(f'  {mark} {label:38s} ΔE {value:.3f} (min {minimum})')
            if value < minimum:
                failed.append(f'{slug}: {label}')
    if failed:
        raise SystemExit('Theme check failed:\n  ' + '\n  '.join(failed))
    print('All themes valid: formats, key names, contrast and bubble separation OK.')


if __name__ == '__main__':
    check_all()
