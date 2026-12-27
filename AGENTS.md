# AGENTS.md

Everything an agent needs to continue this project. It describes the current state only. Keep it that way: when something changes, update the text here instead of adding history.

## Project

**Ario Seno theme for qBittorrent**, repository [cotwitch/qbittorrent-ario-seno-theme](https://github.com/cotwitch/qbittorrent-ario-seno-theme): UI themes for the desktop app **qBittorrent 5.2 and 5.3** (Qt 6). The supported targets are qBittorrent 5.2 and 5.3 with Qt 6 on macOS, Linux and Windows, app language English. The themes are developed on macOS and were also checked in a standard Linux build (Qt 6.10, Fusion style). Windows 11 was checked with qBittorrent 5.3.2 and the black theme (main window and Options). On Linux and Windows the app's Style setting should be Fusion, the default on Windows. On Linux the default is System, and other styles are not tested.

There are four separate themes, built from one stylesheet:

| Theme | Palette | Density |
| --- | --- | --- |
| `black` | `dark` | `normal` |
| `black-condensed` | `dark` | `condensed` |
| `light` | `light` | `normal` |
| `light-condensed` | `light` | `condensed` |

- The dark normal theme follows the Dribbble shot [Redesign Concept of Qbittorent](https://dribbble.com/shots/7841153-Redesign-Concept-of-Qbittorent) as closely as Qt allows. The app window in it is 1397 × 994 px, about 1.46 px per point.
- The design images are not in the repository, because they are the designer's work. Do not add them, link to the shot instead.
- The design is by Ario Seno (`ariodesign` on Dribbble), who asked to be credited. Keep the Credits section in `README.md`.
- This is an independent implementation of the design concept. It is not made or endorsed by Ario Seno or by the qBittorrent project. Keep that note in `README.md` and never suggest otherwise.
- The light themes have no design of their own. They are derived from the dark one.
- Condensed means tighter torrent rows, side panel and bottom tabs. Colours and icons stay the same.

## Working rules

- The only branch is `master`. Commit locally. **Push, tag or publish a release only when the maintainer asks for it.**
- Ask the maintainer before installing any software, with the exact command, and install only what is strictly needed. What building and previewing need is listed under [Prerequisites](#prerequisites).
- Never change qBittorrent's source code to make a theme work. The project ships theme files only.
- Never change, stop or reconfigure a normal qBittorrent instance on the machine you work on. Test with `tools/preview.sh`, which uses its own profile. A preview process has `--profile=/tmp/qbt-theme-preview` on its command line.
- Commit `dist/` together with the sources it was built from.
- Every change should work in all four themes, unless it is meant for one palette or density. Edit `src/`, never `dist/`, and use a token instead of a literal colour.
- Code, comments, commit messages and documentation are in English.
- If your environment does not let you capture the qBittorrent window on the Mac, say what you could not verify and ask the maintainer for a screenshot. Collect the questions into one request.

## Files

| Path | Content |
| --- | --- |
| `build.py` | Builds everything. Pure Python, writes Qt's binary resource format itself, no `rcc` |
| `src/stylesheet.qss` | The stylesheet of all themes, with `${tokens}` |
| `src/config.json` | qBittorrent's own colours (palette, torrent states, log, RSS, pieces bar), with `${tokens}` |
| `src/palettes/{dark,light}.json` | Colour tokens |
| `src/density/{normal,condensed}.json` | Size tokens |
| `src/icons/*.svg` | Icons that replace the app's own, plus our `tab-*.svg` and `toolbar-start.svg` |
| `src/assets/*.svg` | Chevrons, check boxes, radio buttons used by the stylesheet |
| `dist/*.qbtheme` | Built themes, tracked in git |
| `screenshots/*.png` | Pictures of the four themes shown in `README.md`, see [Screenshots](#screenshots) |
| `tools/preview.sh` | Opens a theme in a separate qBittorrent instance (macOS) |
| `tools/make_demo.py` | Creates the sample torrents for the preview |
| `LICENSE` | GNU General Public License v3.0, for this project's own work. The Material Icons keep Apache 2.0, see `src/icons/LICENSE-material-icons.txt` |

## Tokens

`build.py` replaces `${name}` in the stylesheet, `config.json` and all SVG files. Palette and density tokens share one namespace. All palettes must define the same tokens, and so must all density files.

| Palette tokens | Use |
| --- | --- |
| `window`, `sidebar`, `base`, `alternate`, `raised` | Window and toolbar, side panel, lists, every other row, bottom tabs |
| `field`, `control`, `controlhover`, `track` | Inputs, buttons, button hover, empty part of progress bars |
| `select`, `hover`, `sidehover` | Selected and hovered rows |
| `separator`, `scroll`, `scrollhover`, `checkborder` | Lines, scroll bars, check box borders |
| `shadow` | Opacity of the shadows |
| `shadowbase` | Darkest colour of the toolbar shadow over the torrent list. Equals `base` darkened by `shadow`, so change them together |
| `fg`, `fg2`, `muted`, `disabled` | Text, from strongest to weakest |
| `accent`, `accenthover`, `onaccent`, `focus` | Green accent, text on it, keyboard focus ring |
| `highlight`, `onhighlight`, `link` | Highlight and links in the Qt palette |
| `barstart`, `barend`, `bardimstart`, `bardimend` | Progress gradient, normal and dimmed |
| `green`, `greendim`, `blue`, `bluedim`, `yellow`, `orange`, `red`, `pink` | Icon colours |
| `row*` | Text of torrent rows by state |

| Density tokens | Use |
| --- | --- |
| `row`, `rowsmall`, `header` | Heights of table rows, list rows and table headers |
| `listheader` | Header height of the torrent list. Same as `header` |
| `headshadow` | Part of the torrent list header covered by the toolbar shadow: 4 px divided by `listheader` |
| `barmargin` | Space around a progress bar in its row |
| `side`, `sideradius`, `sideicon`, `sidepad`, `sidehead` | Side panel items and section headings |
| `sidetop` | Space between a section heading and its first item |
| `statusmax` | Height of the status filter list: 14 rows of `side` plus `sidetop` |
| `tabmargin`, `tabpad`, `tabpadfocus` | Bottom tabs |
| `menupad` | Menu items |

## Prerequisites

- **Sources:** git.
- **Build:** Python 3.9 or newer on any system. Only the standard library is used, no pip or brew packages. If `python3` is missing on macOS, `xcode-select --install` provides it together with git.
- **Preview:** macOS and qBittorrent 5.2 or 5.3 in `/Applications/qbittorrent.app`, in addition to Python. The path is set in `tools/preview.sh`.
- Selecting a ready theme from `dist/` needs none of this.

## Build and preview

    python3 build.py                 # all themes
    python3 build.py black light     # only the named ones
    tools/preview.sh black           # build one theme and open it with sample torrents

- `build.py` must keep working with Python 3.9.
- The build fails on an unknown token and on a stylesheet `url()` that points to a missing file. The output is deterministic, so equal sources give equal checksums.
- `build.py` replaces the files in `dist/` atomically, because a running qBittorrent keeps them mapped.
- To add a theme, add a line to `THEMES` in `build.py` and, if needed, a palette or density file.
- The preview uses the profile `/tmp/qbt-theme-preview` (the path must stay short, macOS limits the socket path inside it), allows traffic on the loopback interface only, and adds six sample torrents in different states. To stop it, quit that second app. Running the script again replaces the previous preview and deletes its profile.
- qBittorrent reads a theme only at startup, so every change needs a restart. `tools/preview.sh` takes care of that.
- There are no automated tests. After a change, check both palettes and both densities, and look at the main window, Preferences and a context menu. For toolbar changes also check hover, all text modes, the lock menu and a narrow window.

### Testing on Linux

To check the themes for Linux itself, use an unmodified qBittorrent build with the Fusion style. The modified build described below is only for imitating macOS. It is an optional test aid for screenshots, is not part of the project and is never shipped.

If the app window cannot be captured on the Mac, a Linux container with a virtual screen (Xvfb, `xdotool`, a screenshot tool) works well for visual checks. Build qBittorrent from the `v5_2_x` or `v5_3_x` source against Qt 6.10 and use the Fusion style. Turn the macOS branches on by hand (`Q_OS_MACOS`) in `src/gui/mainwindow.cpp` (toolbar separators) and `src/gui/properties/proptabbar.cpp` (tab buttons without icons), and force the lock action visible. Fonts, default icon sizes and focus on click still differ from macOS, so the final check belongs on the Mac.

## Releases

1. Build all themes with `python3 build.py` and check them as described above.
2. Commit `dist/` together with the sources. If the look changed, update the [screenshots](#screenshots) too.
3. Tag the commit `vX.Y.Z` and push the commit and the tag.
4. Create a GitHub release for the tag and attach the four `.qbtheme` files from `dist/`. `README.md` links to the latest release.

## Screenshots

`README.md` shows one PNG per theme from `screenshots/`, named like the theme (`black.png`, `black-condensed.png`, `light.png`, `light-condensed.png`). Each is 2360 px wide, which is a window of about 1180 × 700 points at double resolution, and a PNG without transparency. All four show the same content.

To update them, repeat these steps for every theme:

1. Build the theme and open it with `tools/preview.sh NAME`. Never use a normal profile, so that no private torrent names appear. Every run starts with a fresh profile, so the settings below have to be made each time.
2. Set the window size.
3. Turn off "Use alternating row colors" in Preferences > Behavior.
4. Close Categories, Tags and Trackers in the side panel.
5. Narrow the `#` column and widen Name, so that the names are readable and Down Speed is the last whole column.
6. Select nothing in the list, keep the pointer outside the window and the details panel closed.
7. Capture only the window. On macOS press Shift-Command-4, then Space, then Option-click the window, which leaves out its shadow. Flatten any transparency left at the corners.

If you may not capture the window, ask the maintainer, or use a Linux test build (see [Testing on Linux](#testing-on-linux)) at scale 2 in a virtual screen:

- Crop the menu bar, which macOS does not have in the window.
- The gap under the toolbar is 11 px on Linux instead of 5 px. Raise the top border of `#centralWidget` to 11 px in the test copy only, never in `src/`.

At the end, compare all four side by side and look for private data. If the way the pictures are made changes, update the note under them in `README.md`.

## How qBittorrent loads a theme

- A theme is a `.qbtheme` file, or a folder selected through its `config.json`. Everything is available to the stylesheet under `:/uitheme/`.
- An icon replaces the app's icon when its file name equals the icon id in the qBittorrent source. Icons that the theme lacks come from the app.
- `config.json` holds only colours that qBittorrent knows by name. All ids of colours and icons are in `src/gui/uithemecommon.h`.
- The stylesheet and the palette are read once at startup. They cannot follow a live switch between light and dark in the system, which is why the themes are separate.
- `config.json` could hold separate `colors.light` and `colors.dark`, but a theme has only one stylesheet, so that is not enough for an automatic theme.

Useful source: <https://github.com/qbittorrent/qBittorrent/tree/v5_2_x> and <https://github.com/qbittorrent/qBittorrent/tree/v5_3_x>, mainly `src/gui/uithememanager.cpp`, `mainwindow.cpp`, `transferlistfilterswidget*.cpp`, `progressbarpainter.cpp`, `properties/proptabbar.cpp`. For stylesheet behaviour see `qstylesheetstyle.cpp` in Qt's `qtbase`.

## Design decisions

Keep these unless the maintainer asks for something else.

- **Four separate themes, no automatic one.** A theme file cannot switch its stylesheet between light and dark, and a version built from system colours would not look close enough to the current themes.
- **Differences from the design that stay:** the wrench button in the toolbar, torrent text coloured by state instead of white, and the current toolbar height.
- **No lost functions.** The theme must not hide or disable a control only because the design does not show it.
- **Toolbar:** 26 px icons in 36 × 36 px buttons with 4 px spacing. The lock is a split button whose right part opens a menu. The search field and the "Filter by" selector share one look. All of the app's toolbar text modes (icons only, text only, beside, under) must show complete labels. What does not fit in the window moves behind the arrow at the end of the toolbar.
- **Torrent rows:** text is coloured by state (`row*` tokens): downloading green, seeding blue, checking and moving orange, error red, stopped grey. Stopped torrents (`rowstopped`, `rowdone`) are clearly fainter than running ones. In the light themes all other states have a contrast of at least 7:1 on white.
- **Row heights:** torrents 38 px normal and 22 px condensed, side panel 32 px and 24 px.
- **Alternating rows:** very subtle (`alternate` token), controlled by the app's "Use alternating row colors".
- **Side panel:** the section chevron points down when open and right when collapsed.
- **Keyboard focus:** the ring (`focus` token) appears only when a control was reached with the keyboard, never after a mouse click. Text fields show their border in both cases. Lists have no ring, the selected row shows the position. Section headings in the side panel are underlined instead.
- **Shadows:** as in the design, 4 to 5 px under the toolbar and beside the side panel. Their strength is the `shadow` token, 0.25 in the dark palette and 0.12 in the light one.
- **Progress bars:** always the green to yellow gradient.

## Stylesheet workarounds

These look odd but are needed. Read this before you simplify them.

- **Icon ids are shared.** Changing one file changes every place that uses it:
  - `torrent-start`: toolbar Start, the "Running" filter, context menus
  - `application-rss`: Preferences, the RSS tab, feeds without their own icon
  - `edit-find`: Preferences > Search and the search field (therefore grey)
  - `stopped`: the "Stopped" filter and stopped torrents in the list
  - `downloading`: the "Downloading" filter, downloading torrents and the download speed in the status bar
  - `upload`: the "Seeding" filter, seeding torrents and the upload speed in the status bar
  - `directory`: toolbar Open Destination Folder (new in 5.3), the Content tab outside English on Windows and Linux, context menus, RSS folders
- **White Start button:** the shared icon is red. The button is turned into an arrow button (`qproperty-arrowType`) and `::right-arrow` paints `toolbar-start.svg` over the red icon. Both files share one shape, and the 1 px outline of `toolbar-start.svg` hides the red edge. Change the shape in both. `qproperty-icon` does not work, because the app sets the icon again.
- **Lock button** is matched with `[popupMode="1"]`. `::menu-button` needs a real width, otherwise its menu cannot be clicked.
- **Overflow arrow** at the end of the toolbar is `#qt_toolbar_ext_button`, a button that Qt creates itself.
- **Toolbar icon size** is set with `qproperty-iconSize`. macOS would otherwise use 32 px. Qt adds 3 px to a tool button's content, hence the uneven padding. Do not set a minimum width on the buttons: the toolbar would shrink them and cut the labels.
- **Toolbar left margin:** the toolbar layout takes its margin from the left padding of `QToolBar`, so a larger left padding also makes the toolbar taller. The first button has a `margin-left` instead, matched by its English tooltip (`Add Torrent File`).
- **Toolbar separators:** on macOS the app replaces them with plain widgets. In 5.2 they are 16 px wide spacers, matched by `QToolBar > .QWidget[minimumWidth="16"]`. In 5.3 they are 1 px lines, matched by `QToolBar > .QWidget[maximumWidth="1"]` and given the look and space of the spacers.
- **Bottom tab buttons:** on macOS the app gives them no icon and reserves no space for one. The stylesheet matches them by text (`QPushButton[text="General"]`) and sets icon and width.
- **Side panel and bottom tab icons** need `qproperty-iconSize`. The app sets the size itself, so `icon-size` is ignored.
- **Space below side panel lists:** the app adds half a row below each list. The top padding of the list (`sidetop`) takes from it. In the status list `max-height` (`statusmax`) removes it completely. It must equal 14 rows plus `sidetop`, so update it when the row height or the number of status filters changes, otherwise the last filters are cut off.
- **Status bar speed button:** the app keeps it pressed while alternative speed limits are on, so its pressed state has no background. The red icon shows the state.
- **English only:** the bottom tab icons, the white Start icon and the margin of the first toolbar button depend on English texts. In another language Start is red, the toolbar starts closer to the window edge, and on macOS the tabs have no icons. On Windows and Linux the tabs then show the app's own icon ids, so they have icons in every language and only a few of them differ.
- **Focus ring:** Qt stylesheets have no `:focus-visible`. Controls that accept focus on click get `qproperty-focusPolicy: TabFocus`, so `:focus` can only come from the keyboard. Editable combo boxes are left out because they need the click. The ring takes its 2 px from the padding, so keep each `:focus` padding 2 px smaller than the normal one (`tabpad` and `tabpadfocus` belong together).
- **Property selectors** are evaluated when a widget is first styled, not again when the property changes later.
- **Progress bars in lists** are painted through a `QProgressBar` without a parent. That is why `QWidget QProgressBar` resets the margin for ordinary ones.
- **Filter fields** (the app's class `LineEdit`) have a vertical size policy that makes them grow with their row. `max-height` keeps them at 28 px like the one in the toolbar.
- **Priority selector in file lists** (`TorrentContentWidget QComboBox`) gets the size of its cell from the app. `min-width` lets it cover part of the next column when the cell is too narrow. Its padding is small because Qt already subtracts `::drop-down` from the text area.
- **Section chevron** in the side panel is `QCheckBox::branch`, moved to the right with a negative `spacing`. It uses its own smaller images, `chevron-down-small.svg` and `chevron-right-small.svg`.
- **Shadows:** QSS has no `box-shadow`. The one under the toolbar is `shadow-down.svg` in the top padding of the side panel. Over the torrent list it is a gradient of `QHeaderView` (`shadowbase`, `headshadow`), because macOS does not draw the background image of `TransferListWidget`. The header sections are transparent so that it shows through. The one beside the side panel is painted by the splitter handle, so it follows the panel's width.
  - The app's tab widget class `HidableTabWidget` has no `Q_OBJECT`, so the stylesheet sees it as `QTabWidget`.
  - The thickness of a splitter handle comes from the `height` of `QSplitter::handle` in both directions, because Qt asks for it without a state.
- **Main window background** is a gradient on `#centralWidget`, which paints the narrow strip at the right edge in the colour of the list. The gradient switches to that colour at 98 % of the width, a place that the list covers. The 5 px top border keeps the gap under the toolbar in the colour of the side panel.
- **Qt supports only a subset of CSS** and usually ignores unsupported properties without an error. Check the [Qt Style Sheets Reference](https://doc.qt.io/qt-6/stylesheet-reference.html) first.

## Known limits

- "Make progress bars follow text colors" has no effect. Supporting it would mean dropping the gradient.
- The side panel cannot be narrower than 232 px. When it is wider, the section chevrons stay at their place.
- The highlight of a side panel item cannot reach the window edge, because the app keeps a layout margin there.
- Separators in the status bar and between panels are not visible. The panels can still be resized.
- The shadow of the side panel over the status bar, which the design shows, is missing. The status bar is one widget and cannot follow the width of the panel.
- The sliders in the speed limit dialog have no styling of their own and use the look of the system style.
- With the Fusion style (Windows, Linux) the current row in lists gets a thin frame and a slight gradient. Qt draws this focus frame without telling the stylesheet the widget, so a theme cannot remove it. It shows most in the light themes.
- Not every dialog has been checked. The search results tab and the execution log are among those not checked.

### Differences on Linux and Windows

- The app keeps real toolbar separators and its own tab icons there. The stylesheet covers both cases.
- The lock button is shown only when the tray icon is active.
- Fractional scaling at 125 % and 150 % was checked on Linux.

### Remaining differences from the design

Sizes are in points, measured on macOS in the dark normal theme.

- At the width of the design (957 pt) the search field, "Filter by" and the lock do not fit in the toolbar and move behind the arrow at its end. A narrower "Filter by" selector might solve it; this is an untested idea.
- The distance from the last status filter to the Categories heading is about 41 pt, in the design 36.6 pt.
- The gaps between items in the status bar are about 36 to 43 pt, in the design 28 to 32 pt.

### Not confirmed on a Mac

- The corner under the toolbar at the top right. A small dot of a slightly different shade may still be visible there.
- That the app's Color scheme setting changes the title bar to match the theme.
- The light and condensed themes with the current sizes.
- qBittorrent 5.3, mainly the toolbar separators. The rules for it were checked only in a Linux build.

### Not confirmed on Windows

- The light and condensed themes, and everything outside the main window and Options.
