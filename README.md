# Ario Seno theme for qBittorrent

Four themes for the desktop app qBittorrent 5.2 and 5.3 (Qt 6). They style the whole app: main window, Preferences, dialogs, menus and the RSS tab. The search results tab is styled by the same rules but has not been checked.

| File | Look | Torrent row height |
| --- | --- | --- |
| `dist/black.qbtheme` | dark | 38 px |
| `dist/black-condensed.qbtheme` | dark, tighter rows | 22 px |
| `dist/light.qbtheme` | light | 38 px |
| `dist/light-condensed.qbtheme` | light, tighter rows | 22 px |

The dark theme follows a design by [Ario Seno](https://dribbble.com/ariodesign), see [Credits](#credits). The reference is the Dribbble shot [Redesign Concept of Qbittorent](https://dribbble.com/shots/7841153-Redesign-Concept-of-Qbittorent).

This is an independent implementation of a design concept by [Ario Seno](https://dribbble.com/ariodesign). It is not made or endorsed by them or by the qBittorrent project.

## Screenshots

| `black` | `black-condensed` |
| --- | --- |
| ![Black theme: dark main window with sample torrents](screenshots/black.png) | ![Black condensed theme: dark main window with tighter rows](screenshots/black-condensed.png) |
| **`light`** | **`light-condensed`** |
| ![Light theme: light main window with sample torrents](screenshots/light.png) | ![Light condensed theme: light main window with tighter rows](screenshots/light-condensed.png) |

Rendered with sample torrents in a Linux test build. On macOS the font and the window frame differ slightly.

## Requirements

To use a ready theme:

- qBittorrent 5.2 or 5.3 on macOS, Linux or Windows. The themes are developed on macOS and were also checked in a standard Linux build (Qt 6.10, Fusion style). Windows 11 was checked with qBittorrent 5.3.2 and the black theme (main window and Options).
- App language English. In other languages the Start button in the toolbar is red instead of white, and on macOS the bottom tabs have no icons. On Windows and Linux the bottom tabs have icons in every language, only a few of them differ.

You need nothing else for that. To build or preview the themes yourself, see [Build requirements](#build-requirements).

## Install

1. Download a `.qbtheme` file from the [Releases page](../../releases/latest) and put it in a permanent folder. The same files are also in `dist/`.
2. Open **Preferences > Behavior**. macOS and Linux call it Preferences, Windows calls it Options. On Linux and Windows it is in the **Tools** menu.
3. Tick **Use custom UI Theme** and choose the downloaded file.
4. In the **Transfer List** section on the same page, untick **Use alternating row colors**. It is on by default, but the design has no striped rows.
5. On Linux and Windows, set **Style** on the same page to Fusion. This is the default on Windows. On Linux the default is System, and other styles are not tested.
6. Confirm and restart qBittorrent.
7. Optional: apply the settings in [Match the design](#match-the-design).

Keep the file where it is, because qBittorrent loads it from there at every start. To switch to another theme, choose another file and restart. To go back to the original look, untick the option and restart.

The themes do not follow the light and dark setting of the system. qBittorrent reads a theme only when it starts.

## Match the design

These defaults of qBittorrent differ from the design. All of them are optional.

| Setting | Default | For the design |
| --- | --- | --- |
| **Preferences > Behavior > Use alternating row colors** | on | Off |
| **Preferences > Behavior > Color scheme** | System | Dark for the dark themes, Light for the light ones, so that the title bar matches |
| **Preferences > BitTorrent > Torrent Queueing** | off | On. Adds the four queue buttons to the toolbar and the `#` column to the list. It also limits how many torrents are active at once, so check the limits below it |
| Categories, Tags and Trackers in the side panel | open | Closed. Click a heading to close it |
| Columns (right-click the header of the torrent list) | more columns | Keep `#`, Name, Size, Progress, Status, Seeds, Peers and Down Speed. Drag a heading to change the order |

Leave **Use icons from system theme** and **Make progress bars follow text colors** off, as they are by default. Leave **Use different text colors by torrent states** on: the design has plain white text, but the themes show the state of each torrent by its colour on purpose.

## Useful settings

- **Right-click the toolbar** to show labels next to or under the icons. Buttons that do not fit are behind the arrow at the end of the toolbar.
- On macOS, turn on **System Settings > Keyboard > Keyboard navigation** to reach all buttons with the Tab key. The active control then gets a green ring.

## Troubleshooting

| Problem | What to do |
| --- | --- |
| The theme did not change | Quit qBittorrent completely and open it again. Closing the window may leave it running |
| The original look is back | The theme file was probably moved or deleted. Choose it again |
| The bottom tabs have no icons (macOS) | Set the app language to English and restart |
| Some toolbar buttons are missing | Widen the window or click the arrow at the end of the toolbar |

## Known limits

- "Make progress bars follow text colors" has no effect. The bars always use the green to yellow gradient.
- The side panel cannot be narrower than 232 px.
- "Customize UI Theme…" is not available while a custom theme is in use. That is how qBittorrent works.

## Build requirements

| For | You need |
| --- | --- |
| Getting the sources | git |
| Building, on any system | Python 3.9 or newer. Only its standard library is used, so there are no pip or brew packages to install |
| Preview | macOS and qBittorrent 5.2 or 5.3 in `/Applications/qbittorrent.app`, in addition to Python |

If `python3` is missing on macOS, `xcode-select --install` provides it together with git.

## Build

Get the sources:

    git clone https://github.com/cotwitch/qbittorrent-ario-seno-theme.git
    cd qbittorrent-ario-seno-theme

Build the themes:

    python3 build.py                 # all themes
    python3 build.py black light     # only the named ones

The results are `dist/NAME.qbtheme`. qBittorrent also accepts a theme as a folder, selected through its `config.json`.

## Preview on macOS

    tools/preview.sh black

This builds the theme and opens it in a second qBittorrent with sample torrents. It uses its own temporary profile and only the loopback network, so your normal qBittorrent stays untouched.

To stop the preview, quit that second qBittorrent. Running the script again replaces it.

## Change a theme

| To change | Edit |
| --- | --- |
| Colours | `src/palettes/dark.json`, `src/palettes/light.json` |
| Row heights and spacing | `src/density/normal.json`, `src/density/condensed.json` |
| Shape and layout of controls | `src/stylesheet.qss` |
| Colours of torrent states, log and pieces bar | `src/config.json` |
| Icons | `src/icons/`, named after qBittorrent's icon ids |
| Arrows, check boxes, radio buttons | `src/assets/` |

`${name}` in these files is a token from the palette or density files. Run `python3 build.py` afterwards and restart qBittorrent.

[AGENTS.md](AGENTS.md) explains the technical background, the design decisions and the workarounds in the stylesheet.

## Credits

- **Design:** [Ario Seno](https://dribbble.com/ariodesign) ([onesoira](https://github.com/onesoira) on GitHub). The dark themes follow their [Redesign Concept of Qbittorent](https://dribbble.com/shots/7841153-Redesign-Concept-of-Qbittorent), and the light themes are derived from it. Thank you for sharing it!
- **Idea:** the qBittorrent issue [New Dark Theme Suggestion](https://github.com/qbittorrent/qBittorrent/issues/11917), opened by [Gemsmith](https://github.com/Gemsmith), and everyone who [encouraged this theme](https://github.com/qbittorrent/qBittorrent/issues/11917#issuecomment-815442326) there.
- **Icons:** most are Material Icons, licensed under Apache 2.0. See `src/icons/LICENSE-material-icons.txt`.

## License

The themes are licensed under the GNU General Public License v3.0, see [LICENSE](LICENSE). The Material Icons keep their Apache 2.0 license, see `src/icons/LICENSE-material-icons.txt`. The design itself belongs to Ario Seno.
