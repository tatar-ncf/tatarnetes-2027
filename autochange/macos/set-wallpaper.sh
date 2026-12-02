#!/bin/bash
# Local time; --date is only accepted together with --dry-run.
set -euo pipefail
export LC_ALL=C
dry_run=0
requested_date=''
while [[ $# -gt 0 ]]; do
    case "$1" in
        --dry-run) dry_run=1; shift ;;
        --date) [[ $# -ge 2 ]] || { echo 'Missing --date value' >&2; exit 2; }; requested_date=$2; shift 2 ;;
        *) echo "Usage: $0 [--dry-run [--date YYYY-MM-DD]]" >&2; exit 2 ;;
    esac
done
if [[ -n "$requested_date" && "$dry_run" != 1 ]]; then
    echo '--date requires --dry-run' >&2; exit 2
fi
today=${requested_date:-$(/bin/date +%F)}
if [[ ! "$today" =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2}$ ]] || [[ "$(/bin/date -j -f '%Y-%m-%d' "$today" '+%F' 2>/dev/null)" != "$today" ]]; then
    echo "Invalid date: $today" >&2; exit 2
fi
if [[ "$today" < '2027-01-01' ]]; then today='2027-01-01'; fi
if [[ "$today" > '2027-12-31' ]]; then today='2027-12-31'; fi
months=(january february march april may june july august september october november december)
month=${months[$((10#${today:5:2} - 1))]}
root=${WALLPAPER_DIR:-"$HOME/Pictures/tatar-2027/desktop"}
file=''
# Flat desktop folder; extraction root; month layout; individually extracted ZIPs.
for candidate in "$root/$today.png" "$root/desktop/$today.png" \
    "$root/$month/desktop/$today.png" \
    "$root/tatar-2027-${today:5:2}-$month-desktop/desktop/$today.png"; do
    if [[ -f "$candidate" && -r "$candidate" && -s "$candidate" ]]; then
        file="$(cd "$(dirname "$candidate")" && pwd)/$(basename "$candidate")"
        break
    fi
done
log() {
    if [[ "$dry_run" == 1 ]]; then printf '%s\n' "$*" >&2; return; fi
    mkdir -p "$HOME/Library/Logs"
    printf '[%s] %s\n' "$(/bin/date '+%Y-%m-%d %H:%M:%S %z')" "$*" >> "$HOME/Library/Logs/tatar-wallpaper.log"
}
if [[ -z "$file" ]]; then
    log "Missing wallpaper $today under $root; current wallpaper retained."
    exit 1
fi
if [[ "$dry_run" == 1 ]]; then printf '%s\n' "$file"; exit 0; fi
# Pass as argv: paths containing quotes never become AppleScript source.
if result=$(/usr/bin/osascript - "$file" 2>&1 <<'APPLESCRIPT'
on run argv
    set wallpaperPath to item 1 of argv
    tell application "System Events"
        tell every desktop to set picture to wallpaperPath
    end tell
end run
APPLESCRIPT
); then
    log "Set every accessible desktop to $file"
else
    log "System Events failed; check Privacy & Security > Automation: $result"
    exit 1
fi
