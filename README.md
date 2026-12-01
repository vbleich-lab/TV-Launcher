# TV Launcher for LG webOS

A fast, customizable home screen replacement for **rooted LG webOS TVs**. It shows a clean app bar at the bottom, your HDMI inputs with their real device names, a clock with weather, and lots of design options. Everything can be controlled with the normal remote or the Magic Remote pointer.

![Home screen](docs/screenshots/home.jpg)

> The user interface is currently in **German**.

## Features

### Home screen
- Wide app tiles that show the **original app icons**. The bar scrolls to the right when there are more apps than fit on the screen.
- **HDMI inputs** and settings buttons in a row below the app bar. Inputs show the connected device names (e.g. "PlayStation 5") just like the original LG home screen. Live TV is left out.
- **Clock and weather** (Open-Meteo, no API key needed), with 24 clock designs (digital and analog) and several positions, including "large left" and "large center".
- Replaces the original LG home screen. The Home button opens the launcher, and the original TV settings are still reachable.

### Design
- Tile shapes: square, rounded, pill, **slanted** (the first tile keeps a straight left edge), arrow, **round** (circle, oval, squircle, leaf, drop).
- **3D tile effects**: depth, cover flow, shelf, float, wave, room, with an adjustable strength.
- Tile size, width, border, border color, shadow, gloss, focus effect and focus color.
- Icon size up to 130 %.
- Animations when moving between tiles, and design presets (Glass, Minimal, Neon, Light, Cinema).
- App bar opacity, blur and corner radius.

### Backgrounds
- Galleries shown directly in the settings: **Space**, **Nature**, **Tech** (4K images from Wikimedia Commons) and **Abstract** (8 images made for this launcher, bundled in the app so they load instantly without internet).
- Bing image of the day, your own image URL, dimming, blur, slow zoom ("Ken Burns") and automatic rotation.
- The chosen background is cached, so it appears instantly at the next start.

### App management
- Reorder apps live: long-press OK (also works with the Magic Remote pointer).
- **Red button menu** on any app: Open, Move, Hide, Show hidden apps, **Uninstall** (with confirmation; system apps are protected).
- Refresh app icons with one button in the settings.

### Remote button mapping
- Assign any app or input to the color buttons (red, green, yellow, blue) or the number buttons, just by picking it from a list.
- Uses [LG Input Hook](https://github.com/webosbrew/lginputhook). The launcher writes the key bindings for you.

### Performance
- Icons are stored as blobs in IndexedDB instead of being embedded in the page.
- The app list is cached and shown immediately at startup; non-essential work is delayed.
- An optional performance mode turns off the glass blur effect for older TVs.

## Screenshots

| | |
|---|---|
| ![Slanted tiles with 3D room effect](docs/screenshots/slanted-3d.jpg) | ![Round tiles with analog clock](docs/screenshots/round-analog.jpg) |
| Slanted tiles with 3D "room" effect | Round tiles with an analog clock |
| ![Red button menu](docs/screenshots/context-menu.jpg) | ![Background settings](docs/screenshots/settings-backgrounds.jpg) |
| Red button menu: move, hide, uninstall | Background galleries in the settings |
| ![Remote button mapping](docs/screenshots/remote-keys.jpg) | |
| Remote button mapping | |

*The screenshots were taken in a desktop browser with placeholder icons. On the TV the real app icons are shown.*

## Requirements

- An LG TV with webOS, **rooted** with the [Homebrew Channel](https://github.com/webosbrew/webos-homebrew-channel). Root is needed to read app icons, to replace the home screen and to uninstall apps.
- Optional: [LG Input Hook](https://github.com/webosbrew/lginputhook) for the remote button mapping.
- Tested on an LG 82UP80009LA with webOS 6.2. It is written for the old Chromium engine in webOS 6, so it should also run on newer versions.

## Installation

1. Download the `.ipk` from the [`dist`](dist/) folder.
2. Install it with the [webOS Dev Manager](https://github.com/webosbrew/dev-manager-desktop) or the Homebrew Channel.
3. Open **TV Launcher**, open the settings, go to **Fernbedienung, Startseite & TV** (Remote, start page & TV) and press **Launcher als Startseite einrichten** (set launcher as start page).

To make the launcher the home screen, it installs a small startup script at `/var/lib/webosbrew/init.d/tvlauncher` (source: [`tvlauncher-init.sh`](tvlauncher-init.sh)). The script watches for the LG home screen and opens the launcher instead. You can undo this on the same settings page with **Original-LG-Startseite wiederherstellen** (restore original LG home screen).

## Building

On Linux or WSL with `dpkg-deb` and `python3`:

```sh
./build.sh
```

The package is written to `dist/org.tvlauncher.app_<version>_all.ipk`. The version is taken from `app/appinfo.json`.

## Project structure

```
app/                  The webOS web app (single index.html, icons, bundled backgrounds)
app/bg/               Abstract backgrounds (full size + thumbnails)
packaging/            Debian control file and packageinfo.json for the .ipk
tools/                Python script that generates the abstract backgrounds
tvlauncher-init.sh    Startup script that replaces the LG home screen
dist/                 Ready-to-install .ipk
docs/screenshots/     Screenshots for this README
```

## Credits

- Weather data: [Open-Meteo](https://open-meteo.com/)
- Space, nature and tech photos: [Wikimedia Commons](https://commons.wikimedia.org/) (each image keeps its own license)
- Daily image: Bing
- Root and key hooks: [webosbrew](https://github.com/webosbrew)

## Disclaimer

This is an unofficial project and is not affiliated with LG Electronics. Rooting your TV and replacing system components is at your own risk.
