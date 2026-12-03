#!/usr/bin/env python3
"""Refresh tools/telegram-base/ from Telegram's own sources.

The themes start from Telegram's built-in palettes so every key has a value
designed by Telegram; tools/themes.py only re-tints them. Run this script to
pull newer upstream bases, then rebuild the themes. Pinned commits below were
retrieved on 2026-12-02.
"""
from pathlib import Path
import io
import re
import sys
import urllib.request
import zipfile

BASE = Path(__file__).resolve().parent / 'telegram-base'
LIB_UI = 'a8328500193895ea8badc5051f41dc032f50ab5f'     # desktop-app/lib_ui
TDESKTOP = '41e6b6d632b206daf50cb6708b45b8728df8dc49'   # telegramdesktop/tdesktop
ANDROID = '378037ad3c81fe838d8e16fbf3af0b4b58e9f0df'    # DrKLO/Telegram
SOURCES = {
    'colors.palette': f'https://raw.githubusercontent.com/desktop-app/lib_ui/{LIB_UI}/ui/colors.palette',
    'night.tdesktop-theme': f'https://raw.githubusercontent.com/telegramdesktop/tdesktop/{TDESKTOP}/Telegram/Resources/night.tdesktop-theme',
    'night.attheme': f'https://raw.githubusercontent.com/DrKLO/Telegram/{ANDROID}/TMessagesProj/src/main/assets/night.attheme',
    'ThemeColors.java': f'https://raw.githubusercontent.com/DrKLO/Telegram/{ANDROID}/TMessagesProj/src/main/java/org/telegram/ui/ActionBar/ThemeColors.java',
}
CONSTANTS = {'TELEGRAM_COLOR': 0xFF229AF0, 'TELEGRAM_COLOR_TEXT': 0xFF298ACF, 'DEFAULT_BLACK_TEXT': 0xFF1A1D21}


def get(url):
    with urllib.request.urlopen(url, timeout=60) as r:
        return r.read()


def signed(v):
    return v - (1 << 32) if v >= 1 << 31 else v


def main():
    BASE.mkdir(exist_ok=True)
    (BASE / 'colors.palette').write_bytes(get(SOURCES['colors.palette']))
    with zipfile.ZipFile(io.BytesIO(get(SOURCES['night.tdesktop-theme']))) as z:
        (BASE / 'night.tdesktop-colors').write_bytes(z.read('colors.tdesktop-theme'))
    (BASE / 'night.attheme').write_bytes(get(SOURCES['night.attheme']))
    java = get(SOURCES['ThemeColors.java']).decode()
    names = dict(re.findall(r'colorKeysMap\.put\((key_\w+),\s*"(\w+)"\)', java))
    (BASE / 'android-keys.txt').write_text('\n'.join(sorted(names.values())) + '\n')
    # Classic (default day) Android colours are compiled into ThemeColors.java.
    classic = []
    for key, expr in re.findall(r'defaultColors\[(key_\w+)\]\s*=\s*([^;]+);', java):
        expr = expr.strip()
        if key not in names:
            continue
        if re.fullmatch(r'0x[0-9a-fA-F]{8}', expr):
            classic.append(f'{names[key]}={signed(int(expr, 16))}')
        elif expr in CONSTANTS:
            classic.append(f'{names[key]}={signed(CONSTANTS[expr])}')
    (BASE / 'classic.attheme').write_text('\n'.join(classic) + '\n')
    print(f'{len(names)} Android keys, {len(classic)} classic defaults; bases refreshed in {BASE}', file=sys.stderr)


if __name__ == '__main__':
    main()
