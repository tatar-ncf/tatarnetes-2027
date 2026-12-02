# Daily wallpapers for 2027

- [macOS script](autochange/macos/set-wallpaper.sh) and
  [LaunchAgent template](autochange/macos/org.tatar2027.wallpaper.plist)
- [iOS Shortcuts recipe](autochange/ios-shortcut.md) ([RU](autochange/ios-shortcut.ru.md))
- [Android folder rotation and date-based automation](autochange/android.md)

On macOS, extract the desktop month ZIPs into `~/Pictures/tatar-2027`, merging
their `desktop/` folders. Then, from this repository or the extracted autochange
archive, run:

```sh
bash autochange/macos/set-wallpaper.sh --dry-run
bash autochange/macos/install.sh
```

The [installer](autochange/macos/install.sh) copies the script to
`~/Library/Application Support/tatar-2027/set-wallpaper.sh`, substitutes absolute
paths in `~/Library/LaunchAgents/org.tatar2027.wallpaper.plist`, and uses
`launchctl bootstrap gui/$UID` to enable it. Installation triggers a real first
run. It runs at login and at **00:01 local time**; launchd normally catches up
when the Mac wakes. The first run asks for permission to control **System Events**.
Allow it under **System Settings → Privacy & Security → Automation**. If needed,
run the installed script once from Terminal to see the permission prompt.

To keep images elsewhere, pass the absolute location when installing:

```sh
WALLPAPER_DIR="$HOME/Pictures/tatar-2027" bash autochange/macos/install.sh
```

`WALLPAPER_DIR` accepts the flat directory containing dated PNGs, a root with
`desktop/`, a root with `january/desktop/` … `december/desktop/`, or a root with
individually extracted `tatar-2027-01-january-desktop/desktop/` folders. The
installer saves the setting for launchd; exporting it in a terminal afterwards
does not change the agent. Re-run the installer to change its configuration.

The script targets **every desktop** exposed by System Events, covering attached
displays and Spaces where macOS exposes them. Inactive Spaces and full-screen
Spaces are not reliably scriptable on every macOS version; check each Space
once and set it manually if necessary. It does not modify the wallpaper database.
Before 2027 it selects 1 January; after 2027 it keeps the 31 December sheet.
Missing files leave the current wallpaper intact and produce a log entry in
`~/Library/Logs/tatar-wallpaper.log`. Repeated runs select the same daily image.

Safe checks (no wallpaper changes, no agent loading):

```sh
bash -n autochange/macos/set-wallpaper.sh
bash -n autochange/macos/install.sh
bash -n autochange/macos/uninstall.sh
plutil -lint autochange/macos/org.tatar2027.wallpaper.plist
WALLPAPER_DIR="$PWD/out" bash autochange/macos/set-wallpaper.sh --dry-run --date 2027-07-01
```

The plist in the pack is a template: install it using the script, not by copying
it directly. `--date` is available only with `--dry-run`; dry runs do not write logs.

To uninstall, run `bash autochange/macos/uninstall.sh`. The
[uninstaller](autochange/macos/uninstall.sh) uses `launchctl bootout`, removes the
installed script and plist, and keeps your images, log and current wallpaper.
