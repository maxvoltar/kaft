# Kaft

Kaft is Tim's fully redesigned fork of KOReader (open-source reading app, written in Lua). This file is the project brief, from a planning conversation on 2026-11-21. Claude Code reads it automatically when started in this folder.

## Who and how to work

- Tim is a designer, not a developer. Explain in plain language, lead with what it means for him, and give any steps he must do as numbered steps that say where to do them.
- Build exactly what is asked. If something is left open, do the smallest version that works and ask about the open part in one line.

## Goal

A 6-inch reading device where Tim never sees a screen he did not design. Booting the maker's software and launching Kaft once is acceptable; after that, "home" must always be Kaft.

Tim finds KOReader's engine solid and its interface and UX unacceptable. The work is a complete redesign of the screens on top of the existing engine. One fork runs on both candidate devices, so hardware does not need to be chosen before design starts.

## Required features

1. Add books over USB (or memory card where the device has one)
2. Browse the library, with cover previews
3. Open and read a book, with customisable typography
4. Daily reading stats
5. Current book's cover on the lock screen (before any book is opened, or if the book has no cover: Tim's designed image, the same one the power-off screen uses)
6. Brightness and warmth controls inside the app, so he never leaves it

## Also required (decided 2026-11-21)

These are less visible, but Kaft is not usable without them.

**Formats:** EPUB only. No PDF support, so there is one reading screen to design and no zoom, crop or column controls.

**Reading**
- Table of contents, and a way to go to a page or percentage
- Footnotes open as a pop-up instead of jumping to the end of the book
- Remembers the place in every book; Kaft boots into the last book, and "Continue reading" is the first thing on the home screen
- Hyphenation is automatic and follows the book's language
- Dictionary: long-press a word to see its definition. It works offline from dictionary files added over USB. Kaft uses the dictionary that matches the book's language, quietly falls back to the others if that one lacks the word, and names the source in a footer. There are no arrows to switch dictionaries.
- One fixed page-turn tap layout, with no setting (neither device has page buttons)

**Device**
- Battery level shown, plus a low-battery warning
- Goes to sleep after a few minutes idle and wakes straight back to the page
- Full e-ink refresh every few pages to clear ghosting. Kaft picks the interval; there is no setting.
- Portrait only, rotation locked
- Dark mode: its own palette (decided 2026-11-21), not an inversion. A switch in the Light panel. Pure black page, text dimmed to shade 13 to cut glare and ghosting, pure white for buttons, toggles and edges so they redraw fast. Pictures and covers show as they are. In code, Kaft's screens read colours from the same tokens as Figma; the book page uses the engine's background colour plus a text colour; KOReader's hard-coded black and white (about 200 places in 77 files, most in screens Kaft replaces) must be converted where Kaft still shows them.
- Power-off screen shows the current book's cover. If there is no cover, Tim provides a designed image.

**Screens Tim must design, or he will see KOReader's**
- One message style for every pop-up and error ("couldn't open file", "battery low", and so on)
- The "connected to computer" screen shown while books copy over USB (Kobo)
- Library tidying: delete a book, mark it finished, sort by recent, title or author
- Leftovers from KOReader, in Figma section "7 · Keyboard & leftovers": keyboard (letters, numbers & symbols; only needed if a text field exists), progress message, picture full screen, back-from-link chip, About & licences, crash/restart screen

**Under the hood:** Tim can add his own fonts by copying them to a folder over USB.

## Fonts

**Allo** by Josh Puckett (https://allo.joshpuckett.me/, source https://github.com/joshpuckett/allo) is a free font derived from Inter. It has a roundness axis: 0 sharp, 50 "Friendly", 100 round. Its licence is the SIL Open Font License 1.1, so it can ship inside Kaft. The font files keep their own licence (the AGPL covers Kaft's code, not the fonts). Ship `OFL.txt` and the copyright notice next to the font files. A modified version gets its own name and must not use Josh Puckett's name to promote it. It can't be sold on its own.

- **Interface:** Allo fully rounded (roundness 100). In Figma this is Tim's installed **Allo Variable** with ROND 100 and text optical size (14). Allo's official static fonts are only half rounded, and the device's text engines may not set font axes, so the device build will need static fully rounded files made from the variable font and renamed (e.g. "Allo Round"; a first set, 9 weights, is in `Claude outputs/fonts/Allo Round/` with `OFL.txt`). Not installed on Tim's Mac.
- **Book font list (built in):** Literata, Bitter, Inter, Allo (half rounded: the official static fonts), Allo Round. Fonts Tim adds over USB appear below these.
- **Figma:** all interface text uses 23 semantic text styles, each Allo Variable at ROND 100: `brand/splash`, `brand/wordmark`, `display/number`, `display/input`, `title/large|medium|small`, `heading`, `body/large|medium|default|paragraph|small|small-paragraph`, `label/large|medium|small|status|key`, `caption/default|overline|small|tiny`. Each style's description says where it is used. Book text (Literata), the font-picker labels (each in its own font) and grey annotation notes are not styled. Figma's remote connection for Claude only sees Google Fonts, so font work that needs Allo runs as a small development plugin inside Figma Beta (Tim's Figma app), via Plugins > Development.

## Performance

At least as fast as KOReader, faster where possible. Measure on the real device against stock KOReader: start-up to the page, page turn, opening a book, and the first library scan. Likely wins: load only the plugins Kaft keeps, keep pop-ups small so they redraw only part of the screen, and use pure black and white for things that change often (buttons, sliders), because e-ink updates those with its fastest refresh mode.

## Design limits (e-ink)

**Rule: pagination with clear buttons, never scrolling.** Tim considers scrolling on e-ink broken on every device. Every list (library, contents, fonts, stats) pages with next/previous buttons.

**Colour:** 16 shades of grey, no colour. Figma has two variable collections. **Ink** (primitives, one mode): ink/00 Black … ink/15 White, estimated on-screen looks (real white is light warm grey, real black dark grey; descriptions give the engine value 0x00 … 0xFF), plus `ink-alpha/00 at 10–75%` for overlays. **UI** (semantic, modes Light and Dark): `surface/default`, `surface/placeholder`, `fill/strong`, `fill/track`, `text/primary`, `text/secondary`, `text/on-strong`, `icon/primary`, `border/strong`, `border/subtle`, `overlay/tertiary|secondary|primary`. Screens use only UI tokens; each points at an ink shade, and Dark is its own palette (see Also required > Device; overlays always darken). Set a frame's UI mode to Dark to preview dark mode. Section "0 · E-ink palette" shows the shades, the token table, an overlay table and overlay examples.

**Possible:** rounded corners (anti-aliased), any font, SVG icons, PNG/JPG with transparency, 1 px lines, most layouts.

**Possible, with cost:**
- Light greys read weaker than in Figma; important text stays black.
- Overlays behind pop-ups always darken, in both modes. Three strengths, as Figma variables: `overlay/tertiary` (10%, 25% in dark mode), `overlay/secondary` (20% / 50%), `overlay/primary` (30% / 75%), filled with e-ink black on a full-size rectangle. The device blends black and snaps to the 16 shades; no blur, and text behind gets murky.
- Gradients and soft shadows dither into grain. Hard shadows are fine.
- Dark mode greys other than pure black and white redraw with the slower update, so the dark page stays pure black and controls stay pure white.

**Not possible:** animation or transitions, smooth scrolling, hover states, colour.

**Speed and feel:**
- Pure black and white for anything that changes often (buttons, toggles, sliders, selection): e-ink redraws those with its fastest mode.
- Small sheets instead of full-screen changes: only the changed area redraws.
- Large dark areas leave ghosts, cleared by a full black flash. Dark mode ghosts more and flashes more often.
- Tapping gives instant feedback (the button inverts), because the work behind it may take a moment.
- Nothing updates on its own (no ticking clock, no live battery percentage); refresh those with page turns. A still screen costs no battery.
- Full flashes happen when moving between screens, where a change is expected, not on small interactions.
- Keep fixed things (close, page buttons, status bar) in the same place on every screen: they don't redraw, and muscle memory works.
- UI text in regular weight or heavier, ink/06 or darker for anything that must be read. Thin weights and small light-grey text break up.
- Clara BW's screen is recessed: keep tap targets off the outer few millimetres.
- Warm front light tints everything amber and flattens light greys further.

**Other screen sizes (responsive):** stock KOReader just zooms the interface with screen width. Kaft's screens should instead work like responsive web design: buttons, text and margins keep their physical size, and extra space goes to content (for example, more cover columns on a wider screen). Build this in from the start as each screen is rewritten; it is cheap then and expensive to add later. Tim designs at 6 inches only; each screen needs a one-line rule for what grows (e.g. "covers at least N mm wide, as many columns as fit"). Test other sizes in the Mac preview.

## Typography controls

Shown to the reader (8 controls):
1. Font (built in: Literata, Bitter, Inter, Allo, Allo Round; plus fonts Tim adds)
2. Size
3. Line spacing
4. Margins (one control for all sides)
5. Alignment: justified or left
6. Hyphenation on or off
7. Weight
8. Publisher style on or off: use the book's own fonts and layout. **Off by default.**

Kaft fixes these with no setting: gamma, hinting, kerning, word spacing, word expansion, render DPI, block rendering mode, scroll mode, two-page view, separate top, bottom and side margins, font fine-tuning, CSS style tweaks, CJK width, and status-bar contents and position. Tim designs the status bar once.

## Cut for v1

- Highlights and notes (may return later)
- PDF and other non-EPUB formats
- Developer and power-user plugins: SSH, terminal, text editor, gesture and hotkey mapping, profiles, auto page-turn, vocabulary builder
- Online plugins, unless Wi-Fi stays: OPDS catalogues, news downloader, Wallabag, cloud storage, Calibre wireless

Keep these plugins, hidden behind Kaft's own screens: `coverbrowser` (cover grid), `coverimage` (cover on lock and power-off screens), `statistics` (reading stats), `autosuspend` (sleep when idle).

## Hardware (6-inch is a must, warm front light required)

| | Kobo Clara BW | Boox Go 6 Gen II |
|---|---|---|
| Screen | 1072 x 1448, recessed | 1072 x 1448, flush |
| System | Kobo's Linux | Android 11 |
| Memory card | No | Yes (microSD) |
| Leftover maker screens | Startup logo only | Startup, power-off dialog, system pop-ups, swipe-down panel, keyboard |
| Lock screen | Drawn by the app | Boox draws it; app overwrites the image file it shows |

No device has been bought yet.

## State of this folder

- Cloned from https://github.com/koreader/koreader on 2026-11-21 (master). KOReader's remote is named `upstream`. Kaft's own code lives in the private GitHub repo https://github.com/maxvoltar/kaft (remote `origin`, created 2026-11-21). Private is fine under the AGPL until Kaft is distributed. Work happens on the `main` branch (pushed); `master` still matches KOReader.
- All bundled components (git submodules) are downloaded.
- The Mac preview has NOT been built yet. Run `./kaft-setup.sh` once (installs build tools with Homebrew, then builds; expect a long first build).
- After that, `./kaft-preview.sh` opens the preview at the Clara's screen size (1072 x 1448, 300 DPI).
- Both scripts were written without being run on a Mac. If one fails, fix it and update this section.

## Where things are

- `frontend/` is the interface code (Lua). Most redesign work happens here.
- `frontend/ui/widget/` holds the building blocks of every screen.
- `frontend/apps/filemanager/` is the library browser; `frontend/apps/reader/` is the reading screen.
- `plugins/` holds optional features, including `coverbrowser.koplugin` (cover grid) and `statistics.koplugin` (reading stats).
- `base/` is the engine (C/C++). Avoid changing it.
- `doc/Building.md` is KOReader's own build guide.

## Preview commands

- `./kodev build` builds the emulator; `./kodev run -s kobo-clara` runs it at the Clara's size.
- Custom size: `./kodev run -W 1072 -H 1448 -D 300`.
- Interface (Lua) changes need no rebuild, only a relaunch.

The preview does not show e-ink refresh, true physical size, the front light, sleep and lock screens, or USB transfer. Those need a real device.

## Known risks to check before buying

- Kobo firmware 5.x: NickelMenu (the usual way to launch third-party software) does not work on it, and some Clara BW units sold in Europe reportedly ship with it. KOReader publishes a separate build for 5.x. How to launch a custom app on 5.x is unconfirmed.
- Boox light control from KOReader is per-model and may not work out of the box on the Go 6 Gen II.
- Boox does not appear as a drive on a Mac without a helper app; the memory card is the easier route.
- Android "kiosk mode" might hide Boox's swipe-down panel and pop-ups. Untested on Boox.
- Kobo's startup script can be edited to boot straight into the app. A firmware update would undo it.

## Licence

KOReader is AGPL-3.0. A fork that is distributed must stay open source under the same licence.

## Not yet decided

- Which device to buy
- Whether Wi-Fi features stay or the device is deliberately offline
- Whether to keep reading-position sync (`kosync.koplugin`). The code is self-contained and easy to keep, but it needs Wi-Fi, a sync account and server, and the same book file on each device. It only syncs with other KOReader-based apps, not Kobo or Kindle apps. Keeping it adds screens to design: Wi-Fi network picker, password keyboard (on Kobo, Kaft draws its own; on Boox, Android's keyboard appears) and account login.
- Design direction for the library, reader, stats and lock screens
