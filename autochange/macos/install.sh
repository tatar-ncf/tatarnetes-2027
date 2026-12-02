#!/bin/bash
set -euo pipefail
source_dir=$(cd "$(dirname "$0")" && pwd)
app_dir="$HOME/Library/Application Support/tatar-2027"
plist="$HOME/Library/LaunchAgents/org.tatar2027.wallpaper.plist"
wallpaper_dir=${WALLPAPER_DIR:-"$HOME/Pictures/tatar-2027/desktop"}
[[ "$wallpaper_dir" == /* ]] || { echo 'WALLPAPER_DIR must be an absolute path.' >&2; exit 2; }
mkdir -p "$app_dir" "$HOME/Library/LaunchAgents" "$HOME/Library/Logs"
/bin/cp "$source_dir/set-wallpaper.sh" "$app_dir/set-wallpaper.sh"
/bin/chmod 755 "$app_dir/set-wallpaper.sh"
/bin/cp "$source_dir/org.tatar2027.wallpaper.plist" "$plist"
# plutil inserts strings safely, including XML metacharacters and spaces.
/usr/bin/plutil -replace ProgramArguments.1 -string "$app_dir/set-wallpaper.sh" "$plist"
/usr/bin/plutil -replace EnvironmentVariables.WALLPAPER_DIR -string "$wallpaper_dir" "$plist"
/usr/bin/plutil -lint "$plist"
if /bin/launchctl print "gui/$UID/org.tatar2027.wallpaper" >/dev/null 2>&1; then
    /bin/launchctl bootout "gui/$UID/org.tatar2027.wallpaper"
fi
/bin/launchctl bootstrap "gui/$UID" "$plist"
printf 'Installed %s\nLaunchAgent: %s\nWallpaper folder: %s\nRuns at login and daily at 00:01 local time.\n' "$app_dir/set-wallpaper.sh" "$plist" "$wallpaper_dir"
echo 'The first run may ask for permission to control System Events; allow it in Privacy & Security > Automation.'
