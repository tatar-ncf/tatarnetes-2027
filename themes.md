# Telegram themes

- **Ковёр / kover**: a dark green carpet, gold accents and red highlights.
- **Ичиги / ichigi**: warm burgundy leather with turquoise, red, gold and green details.
- **Катык / katyk**: milk and cream, green accents and soft gold ornament.

Build with `.venv/bin/python tools/themes.py` after the background tiles exist.
Files are in `out/themes/`; compare them in `out/preview-themes.png`.
Previews are mock chat windows, not client screenshots.

**Desktop:** send `kover.tdesktop-theme`, `ichigi.tdesktop-theme` or
`katyk.tdesktop-theme` to Saved Messages, open the file in Telegram Desktop,
then apply the theme. Each ZIP contains `colors.tdesktop-theme` and the repeating
`tiled.png`. This targets Telegram Desktop, not the separate native macOS app.
[Desktop format reference](https://github.com/telegramdesktop/tdesktop/wiki/Theme-Reference).

**Android:** send the matching `.attheme` to Saved Messages, tap it, preview and
apply. These files have signed 32-bit ARGB colour entries followed by a `WPS`
embedded JPEG: the pattern is already repeated across a portrait image.
`chat_wallpaper=0` enables that image; a solid nonzero colour would override it.
[Android theme parser and wallpaper loader](https://github.com/DrKLO/Telegram/blob/master/TMessagesProj/src/main/java/org/telegram/ui/ActionBar/Theme.java).

**iOS:** these Desktop/Android files cannot be imported on iOS. Recreate the
palette in the app and share its cloud theme instead:

1. Open **Settings → Appearance → Chat Themes**. Start with a dark base for
   Ковёр/Ичиги or a light base for Катык. Long-press a theme to edit it, or choose
   **Create New Theme** (some versions put **Create a New Theme** in the ⋯ menu).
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
| Accent | `#F6D26B` | `#59D8C6` | `#0F5C34` |
| Chat background | `#102D22` | `#2B181D` | `#FBF6E9` |
| Incoming bubble | `#224936` | `#4A2E33` | `#FFFDF6` |
| Outgoing bubble | `#0F5C34` | `#155348` | `#DCEBD6` |
| Message text | `#FBF6E9` | `#FBF6E9` | `#2B1D14` |
| Gold detail | `#E3A81A` | `#F6D26B` | `#B07C0A` |
| Red highlight | `#EF7778` | `#FF8588` | `#B52330` |

To use the matching pattern on iOS, extract `tiled.png` from the Desktop ZIP
and select it as a photo background; iOS may crop it rather than repeat it.
Menu wording and available colour controls vary with Telegram version.
[Telegram's cloud theme guide](https://core.telegram.org/themes) describes
in-app creation, the web editor and shareable theme links.
