#!/bin/bash
set -euo pipefail
plist="$HOME/Library/LaunchAgents/org.tatar2027.wallpaper.plist"
app_dir="$HOME/Library/Application Support/tatar-2027"
if /bin/launchctl print "gui/$UID/org.tatar2027.wallpaper" >/dev/null 2>&1; then
    /bin/launchctl bootout "gui/$UID/org.tatar2027.wallpaper"
    echo 'Stopped org.tatar2027.wallpaper.'
fi
rm -f "$plist" "$app_dir/set-wallpaper.sh"
if [[ -d "$app_dir" ]]; then rmdir "$app_dir" 2>/dev/null || true; fi
echo 'Removed wallpaper script and LaunchAgent. Kept images, current wallpaper and log.'
