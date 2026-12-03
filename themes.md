# Telegram themes

- **Ковёр / kover** is the main night theme: dark graphite with an emerald tint,
  a muted emerald outgoing bubble, a fresh emerald accent and a little gold.
- **Ичиги / ichigi** is a second night theme tinted with deep burgundy leather,
  with a turquoise accent and muted teal outgoing bubbles.
- **Катык / katyk** is a day theme: white panels, a milky cream chat background,
  soft green outgoing bubbles and an emerald accent.

Each theme starts from Telegram's own built-in palette, so every one of several
hundred keys keeps a value designed by Telegram: Night for Ковёр and Ичиги,
Classic (Day) for Катык. The generator shifts Telegram's blue family into the
theme's hues in the OKLCH colour space and then sets the colours that give the
theme its identity. The bases live in `tools/telegram-base/` and are refreshed by
`tools/fetch_telegram_bases.py`, which pins the upstream commits:
`desktop-app/lib_ui` `ui/colors.palette`, tdesktop's `night.tdesktop-theme`,
Android's `night.attheme` and the Classic defaults from `ThemeColors.java`.

The chat background is a smooth gradient with the doodles from
`out/backgrounds/svg/pattern.svg` drawn a few percent lighter (or darker for
Катык) than the background, so the pattern reads as texture behind the messages.

Build with `.venv/bin/python tools/themes.py`. Files are written to `out/themes/`;
`preview-kover.png`, `preview-ichigi.png` and `preview-katyk.png` there are mock
Telegram Desktop windows drawn at 2x from the theme's own colours, and
`out/preview-themes.png` shows all three. The build ends with
`tools/check_themes.py`, which can also be run on its own. It checks the file
formats, that every key exists in Telegram's palette, the WCAG contrast of
message text, links, times and secondary text, and that incoming bubbles,
outgoing bubbles and the chat background are visibly different.

| Contrast (desktop) | Ковёр | Ичиги | Катык |
|---|---|---|---|
| Text on incoming bubble | 13.4:1 | 13.2:1 | 18.9:1 |
| Text on outgoing bubble | 7.3:1 | 8.2:1 | 16.6:1 |
| Link on incoming bubble | 8.0:1 | 8.4:1 | 5.9:1 |
| Time on outgoing bubble | 4.2:1 | 4.8:1 | 3.7:1 |
| Secondary text on panels | 5.1:1 | 5.0:1 | 3.3:1 |

**Desktop:** send `kover.tdesktop-theme`, `ichigi.tdesktop-theme` or
`katyk.tdesktop-theme` to Saved Messages, open the file in Telegram Desktop,
then apply the theme. Each ZIP contains `colors.tdesktop-theme` and
`background.jpg`, which Telegram scales to fill the chat. This targets Telegram
Desktop, not the separate native macOS app.
[Desktop format reference](https://github.com/telegramdesktop/tdesktop/wiki/Theme-Reference).

**Android:** send the matching `.attheme` to Saved Messages, tap it, preview and
apply. These files have signed 32-bit ARGB colour entries followed by a `WPS`
embedded portrait JPEG with the same gradient and pattern.
`chat_wallpaper=0` enables that image; a solid nonzero colour would override it.
[Android theme parser and wallpaper loader](https://github.com/DrKLO/Telegram/blob/master/TMessagesProj/src/main/java/org/telegram/ui/ActionBar/Theme.java).

**iOS:** these Desktop/Android files cannot be imported on iOS. Recreate the
palette in the app and share its cloud theme instead:

1. Open **Settings → Appearance → Chat Themes**. Start with Night (or Tinted
   Night) for Ковёр/Ичиги and Day for Катык. Long-press a theme to edit it, or
   choose **Create New Theme** (some versions put **Create a New Theme** in the
   ⋯ menu).
2. Set the accent using the custom colour picker and the hex value below.
3. Name and save the theme, then long-press it and choose **Edit**. Set the
   background and message colours using the table. If the simplified editor
   exposes only outgoing messages, incoming bubbles retain the base theme;
   use the [online theme editor](https://themes.telegram.org/) for further control.
4. Save. Long-press the custom theme and choose **Share** / **Share Theme**;
   copy its `https://t.me/addtheme/<your-theme-slug>` link. This pack does not
   include a prepublished cloud link.

| Colour | Ковёр | Ичиги | Катык |
|---|---|---|---|
| Accent (buttons, badges) | `#2FA37D` | `#1D928E` | `#1F8A4C` |
| Links and online status | `#5FD4A6` | `#5FD6CF` | `#13743A` |
| Panels | `#17211F` | `#23171B` | `#FFFFFF` |
| Chat background | `#0E1D1A` | `#221117` | `#EFE5C9` |
| Incoming bubble | `#1E2B28` | `#35232A` | `#FFFFFF` |
| Outgoing bubble | `#235A4A` | `#1D4F4F` | `#E2F7CC` |
| Message text | `#F2F5F4` | `#F6F1F0` | `#111111` |
| Read ticks | `#7FE0B6` | `#74E0D6` | `#2F8A3C` |
| Gold detail | `#E5B85B` | `#E9BD62` | `#B8860B` |

To use the matching pattern on iOS, extract `background.jpg` from the Desktop
ZIP and select it as a photo background. Menu wording and available colour
controls vary with Telegram version.
[Telegram's cloud theme guide](https://core.telegram.org/themes) describes
in-app creation, the web editor and shareable theme links.
