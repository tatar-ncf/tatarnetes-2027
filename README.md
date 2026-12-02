# Tatarnetes 2027 — New Year art pack

A vector art pack for the New Year. It contains a tear-off calendar wallpaper for every day of 2027 and Telegram stickers that can also be printed and cut on a plotter. Everything is drawn as hand-written SVG by a Python generator, so one character library feeds every format. The concept is in `CONCEPT.md` (Russian: `CONCEPT.ru.md`).

## Add to Telegram

- Stickers (40): https://t.me/addstickers/tatarnetes2027
- Video stickers (6): https://t.me/addstickers/tatarnetes2027_live
- Custom emoji (33): https://t.me/addemoji/tatarnetes2027_emoji

Open a link in Telegram and tap «Add». Sending custom emoji requires Telegram Premium; everyone sees them in messages.

The current batch covers the character library, wallpapers for every day of 2027 for desktop and phone (February is "Shüräle in the data centre", March the spring thaw with kalfak-ops and Nauruz, April Su anasy and the golden comb with the Day of the native language on the 26th, May the kystybyi month where everything is wrapped in sidecars, June Sabantuy with every contest as a Kubernetes failure mode, July a cluster boiling in the Kazan cauldron, August the bälesh monolith sawn into chak-chak microservices with a Republic Day card on the 30th, September äbi studying for the CKA exam, October goose plucking as garbage collection, November wedding season where the matchmaker schedules pods and kalym is the cloud bill, December Kysh babai shipping the release while Kar kyzy keeps quorum, with a New Year card on the 31st), forty stickers (six of them Telegram video stickers), thirty-three Telegram emoji, a Slack emoji pack with four animated GIFs, a seamless chat background in light and dark variants, three Telegram colour themes, and scripts that change the wallpaper every day.

## Build

```sh
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt   # once
python3 build.py                  # everything
python3 build.py characters       # character sheet only
python3 build.py stickers         # stickers, print files and sheets
python3 build.py january 1 2 31   # selected January days only
python3 build.py february         # February wallpapers
python3 build.py march            # one month: january … december
python3 build.py emoji            # Telegram custom emoji
python3 build.py slack            # Slack emoji pack and zip
python3 build.py backgrounds      # chat background tiles
python3 build.py phrases          # regenerate data/phrases-review.md
.venv/bin/python tools/themes.py  # Telegram colour themes into out/themes
.venv/bin/python tools/release.py # per-month zips and the rest of the pack into out/release
```

The script needs `rsvg-convert`, ImageMagick 7 (`magick`) and `cwebp` on the PATH. The die-cut step needs numpy, scipy, scikit-image and Pillow; when they are missing, `build.py` re-runs itself under `.venv/bin/python`. `JOBS=4 python3 build.py january` renders days in parallel.

All fonts are bundled in `fonts/` under the SIL Open Font License, each with its `OFL.txt`: Oswald, PT Sans, PT Serif, PT Mono, Lobster, Pacifico, Rubik, Nunito and Noto Naskh Arabic. Rendering goes through fontconfig with `fonts/fonts.conf`, so no system font is used, and `src/fonts.py` checks that every font covers the Tatar letters Ә Ө Ү Җ Ң Һ.

## What is on the images

Each day has a gag scene: an absurd premise, a Kubernetes meaning and a Tatar detail. The scene takes most of the wallpaper, and the calendar sheet takes about a quarter of the desktop width. Tatar phrases on the images carry a small Russian translation and nothing else; the joke is not explained on the picture. The meaning of each gag is kept in the `gag_ru` column of the day table. Days marked `card` are drawn in the greeting-card register: 3D WordArt blessing, flares, doves, roses, a gold frame, and a kitten and a puppy in tiubeteikas. About one day in eight the Chuvash neighbour sneaks into the picture.

The word "Tatarnetes" appears only in pack and file names, never on the images.

## Stickers for print

Every sticker is one piece. Characters, props and the caption plate overlap, and the build turns their union into a white border 1.2 mm wide, closes small gaps and fills holes. The cut line runs 1.5 mm outside the border, and white bleed runs 2 mm further. At print scale a sticker is about 60–70 mm across.

The build stops with an error when any of the following happens:
- the border falls apart into several pieces;
- a bridge is narrower than 3 mm;
- the art touches the edge of the canvas;
- the cut line is anything other than exactly one closed contour.

For each sticker it writes:
- `out/stickers/NN-name.webp`, 512 px for Telegram;
- `out/print/NN-name.pdf` and `.svg` with the artwork and a separate cut path in the spot colour `CutContour` (100% magenta, hairline);
- `out/print/sheet-A3.pdf` (all forty) and `out/print/sheet-A4.pdf`.

`out/print/` is not committed; `python3 build.py stickers` recreates it. `stickers-guide.md` explains every sticker and when to send it.

## Layout

| Path | What it is |
|---|---|
| `src/kit.py` | palette, outline style, faces with expressions, tiubeteika, Tatar ornament (tulip, islimi, tamga), sparkles, roses |
| `src/characters.py` | characters with parametric poses and expressions, including both Chuvash neighbours, plus props |
| `src/gags.py` | one gag scene per day on a 1600×1000 stage, with speech bubbles and translations |
| `src/scenes.py` | backgrounds: kitchen, bathhouse, village, lake with the Kazan kremlin, data centre, forest, hallway |
| `src/wallpaper.py` | the calendar sheet, greeting-card decorations, WordArt, photobombs and the layout of both formats |
| `src/stickers.py` | the forty sticker compositions; `src/stickers_anim.py` animates six of them |
| `src/diecut.py` | the die-cut pipeline and the PDF and SVG writers |
| `src/fonts.py` | font roles, fontconfig environment and the coverage check |
| `src/alif.py` | Cyrillic to Latin and Arabic script, a port of `tatarnetes/lib/alif.sh` |
| `data/days-2027-MM.tsv` | one row per day: scene, gag, blessing and holiday in Tatar and Russian, register, photobomb |
| `data/phrases-review.md` | every Tatar phrase on the images with its Russian meaning, for a native speaker to check |
| `out/preview-*.png` | contact sheets for review |
| `out/<month>/` | wallpapers, 3840×2160 and 1290×2796 (generated, not committed) |
| `out/emoji/` | Telegram custom emoji, 100×100 WebP, with source SVG |
| `out/slack-emoji/`, `out/slack-emoji.zip` | Slack emoji, 128×128 PNG and GIF; upload steps in `slack-emoji.md` |
| `tools/themes.py`, `themes.md` | Telegram themes «Ковёр», «Ичиги», «Катык» for Desktop and Android, and a recipe for iOS |
| `autochange/`, `autochange.md` | daily wallpaper change: launchd agent for macOS, Shortcuts recipe for iPhone, notes for Android |
| `tools/release.py` | packs `out/release/`: desktop and phone zips per month, stickers, emoji, themes, checksums |
| `out/backgrounds/` | 2560×2560 seamless chat background tiles: light, dark, and the doodles alone on transparent for Telegram's pattern backgrounds |
| `src/emoji.py`, `src/pattern.py` | the emoji set and the doodle pattern |
| `src/gags_feb.py` … `src/gags_dec.py` | the gag scenes for February to December |
| `src/slack.py` | the Slack emoji pack |

## License

Apache License 2.0. Bundled fonts keep their own SIL Open Font License.
