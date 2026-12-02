# Tatarnetes 2027 — New Year art pack

A vector art pack for the New Year: tear-off calendar wallpapers for every day of 2027, Telegram stickers, and later emoji, chat backgrounds and print stickers. Everything is drawn as hand-written SVG by a Python generator, so one character library feeds every format. The concept (in Russian) is in `CONCEPT.md`.

This is the first trial batch: the character library, January 2027 wallpapers (desktop and phone), and 12 stickers.

## Build

```sh
python3 build.py                  # everything
python3 build.py characters       # character sheet only
python3 build.py stickers         # stickers only
python3 build.py january 1 2 31   # selected January days only
```

The script needs `rsvg-convert`, ImageMagick 7 (`magick`) and `cwebp`. Fonts come from macOS: DIN Condensed, American Typewriter, PT Serif, Snell Roundhand, Phosphate and Geeza Pro (Arabic script). `JOBS=4 python3 build.py january` renders days in parallel.

## Layout

| Path | What it is |
|---|---|
| `src/kit.py` | palette, outline style, faces with expressions, tiubeteika, Tatar ornament (tulip, islimi, tamga), sparkles, roses |
| `src/characters.py` | characters with parametric poses and expressions, plus props (sandyk, bälesh, chak-chak, katyk, kazan) |
| `src/scenes.py` | scene grammar `hero.action+hero.action\|object\|setting`, settings (kitchen, bathhouse, village, lake with the Kazan kremlin, data centre, forest, hallway) |
| `src/wallpaper.py` | the tear-off calendar sheet: pad, made-up holiday, daily blessing, date in three scripts, tea-break times, greeting-card register |
| `src/stickers.py` | the 12 trial Telegram stickers |
| `src/alif.py` | Cyrillic to Latin and Arabic script, a port of `tatarnetes/lib/alif.sh` |
| `data/days-2027-01.tsv` | one row per day: date, theme, scene, blessing and holiday in Tatar and Russian, register (`calm` or `card`), Chuvash neighbour photobomb edge |
| `data/phrases-review.md` | every Tatar phrase on the images with its Russian meaning, for a native speaker to check |
| `out/preview-*.png` | contact sheets for review |
| `out/stickers/` | stickers as 512x512 PNG and WebP with a white outline, plus source SVG |
| `out/characters/` | the character library, one SVG and PNG per character |
| `out/january/` | wallpapers, 3840x2160 and 1290x2796 (generated, not committed) |

## Editing texts

Texts live in `data/days-2027-01.tsv`; edit a row and rebuild that day. The scene column combines presets from `PRESETS` in `src/scenes.py` with an object and a setting, for example `zilant.hangover+abi.katyk|katyk|kitchen`. Weekdays use the calm register; weekends and holidays marked `card` get the full greeting-card treatment.

The word "Tatarnetes" appears only in pack and file names, never on the images.

## License

Apache License 2.0.
