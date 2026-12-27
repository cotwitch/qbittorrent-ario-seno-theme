#!/bin/bash
# Open a theme in a separate qBittorrent instance with its own profile and sample torrents.
# Torrent traffic is limited to the loopback interface and your normal profile is never touched.
#   tools/preview.sh black
set -e
cd "$(dirname "$0")/.."
THEME=${1:-black}
APP=/Applications/qbittorrent.app/Contents/MacOS/qbittorrent
DEMO="$PWD/build/demo"
# Keep this path short: macOS limits the length of the socket path inside it.
PROFILE="/tmp/qbt-theme-preview"
CONFIG="$PROFILE/qBittorrent/config"

python3 build.py "$THEME"
if [ -f build/preview.pid ] && ps -p "$(cat build/preview.pid)" -o command= | grep -q -- "--profile=$PROFILE"; then
  kill "$(cat build/preview.pid)"
  sleep 3
fi
rm -rf "$DEMO" "$PROFILE"
python3 tools/make_demo.py "$DEMO"
mkdir -p "$CONFIG"
cat > "$CONFIG/qBittorrent.ini" <<INI
[LegalNotice]
Accepted=true
[BitTorrent]
Session\\QueueingSystemEnabled=true
Session\\DefaultSavePath=$DEMO/data
Session\\Interface=lo0
Session\\InterfaceName=lo0
[Preferences]
Advanced\\updateCheck=false
Connection\\ResolvePeerCountries=false
General\\Locale=en
General\\UseCustomUITheme=true
General\\CustomUIThemePath=$PWD/dist/$THEME.qbtheme
INI

"$APP" "--profile=$PROFILE" > build/preview.log 2>&1 &
echo $! > build/preview.pid
sleep 5
for file in "$DEMO"/torrents/*.torrent; do
  stopped=false
  case "$file" in *Fedora*|*Field*) stopped=true ;; esac
  "$APP" "--profile=$PROFILE" --skip-dialog=true --add-stopped=$stopped "$file"
done
sleep 5
count=$(find "$PROFILE" -name '*.fastresume' | wc -l | tr -d ' ')
[ "$count" -eq 6 ] || { echo "Only $count of 6 sample torrents were added, see build/preview.log" >&2; exit 1; }
echo "Preview of $THEME is running (pid $(cat build/preview.pid))"
