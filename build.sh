#!/bin/sh
# Builds dist/org.tvlauncher.app_<version>_all.ipk from the app/ folder.
# Requires: dpkg-deb, python3 (Linux or WSL).
set -e
cd "$(dirname "$0")"
VERSION=$(python3 -c "import json;print(json.load(open('app/appinfo.json'))['version'])")
ID=org.tvlauncher.app
ROOT=build/pkg
rm -rf build && mkdir -p "$ROOT/DEBIAN" "$ROOT/usr/palm/applications/$ID" "$ROOT/usr/palm/packages/$ID" dist

cp app/appinfo.json app/index.html app/icon.png app/largeIcon.png "$ROOT/usr/palm/applications/$ID/"
cp -r app/bg "$ROOT/usr/palm/applications/$ID/"
sed "s/\"version\":\"[^\"]*\"/\"version\":\"$VERSION\"/" packaging/packageinfo/packageinfo.json > "$ROOT/usr/palm/packages/$ID/packageinfo.json"
chmod -R u=rwX,go=rX "$ROOT/usr"

SIZE=$(du -sk "$ROOT/usr" | cut -f1)
sed -e "s/^Version:.*/Version: $VERSION/" -e "s/^Installed-Size:.*/Installed-Size: $SIZE/" \
    packaging/DEBIAN/control > "$ROOT/DEBIAN/control"

dpkg-deb -Zgzip --root-owner-group --build "$ROOT" "dist/${ID}_${VERSION}_all.ipk"
echo "Built dist/${ID}_${VERSION}_all.ipk"
