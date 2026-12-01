#!/bin/sh
# TVL_VER=2
# TV Launcher - ersetzt die LG-Startseite (Homebrew Channel init.d)
# Entfernen: rm /var/lib/webosbrew/init.d/tvlauncher  (oder im Launcher: "Original-LG-Startseite wiederherstellen")
LAUNCHER=org.tvlauncher.app
HOME_IDS="com.webos.app.home com.webos.app.homeconnect com.webos.app.launcher"
PIDF=/tmp/tvlauncher-watch.pid
[ -f "$PIDF" ] && kill "$(cat "$PIDF")" 2>/dev/null

watch_home() {
  sleep 2
  while true; do
    FG=$(luna-send -n 1 luna://com.webos.applicationManager/getForegroundAppInfo '{}' 2>/dev/null | sed -n 's/.*"appId": *"\([^"]*\)".*/\1/p')
    case " $HOME_IDS " in
      *" $FG "*)
        if [ -n "$FG" ] && [ ! -f /tmp/tvl_bypass ]; then
          luna-send -n 1 luna://com.webos.applicationManager/launch "{\"id\":\"$LAUNCHER\"}" >/dev/null 2>&1
          sleep 2
        fi ;;
      *)
        if [ -n "$FG" ] && [ "$FG" != "$LAUNCHER" ] && [ -f /tmp/tvl_bypass ]; then rm -f /tmp/tvl_bypass; fi ;;
    esac
    sleep 1
  done
}

watch_home </dev/null >/dev/null 2>&1 &
echo $! > "$PIDF"
exit 0
