# Kaft: one design, two forks

This is the master list of Kaft's core features and where the two forks differ.
The goal is to keep them as close as possible. The design language is the same
everywhere; a fork may differ only for a reason in one of three groups:

- **Hardware**: what the device can do (wake from sleep, buttons, warm light, gray levels).
- **Screen size**: room for more on a bigger screen.
- **Ecosystem**: what CrossPoint or KOReader brings (plugins, sync, file formats, the host OS).

| Fork | Repository | Branch | State checked |
|---|---|---|---|
| Kaft for CrossPoint ("CP") | maxvoltar/kaft-crosspoint | `theme` | 1.1.0 (2fea890), 20 Dec 2026 |
| Kaft for KOReader ("KO") | maxvoltar/kaft-koreader | `main` | 850076a on Tim's Mac (3 commits ahead of GitHub: tap target cards, sleep clock, shorter settings), 20 Dec 2026 |

**How to read the status column**

- ✅ **Same**: both forks do this the same way.
- 🟦 **Deliberate**: a different choice, with Tim's OK, for the reason given.
- 🟨 **Open**: the forks differ and nobody has decided yet. Each one needs a call: align, or make it deliberate.

**Keeping it current**: every change that adds, removes or changes a feature in
either fork updates its row here in the same batch. When an 🟨 row is decided,
it becomes ✅ (after both forks match) or 🟦 (with the reason).

---

## 1. Rules both forks follow

These are the non-negotiables. They come from `.agents/rules/kaft.md` in the
CrossPoint fork; the KOReader fork has no written copy yet (see the audit).

1. If a screen, setting or control does not help someone read, it is not there.
2. Build exactly what the Figma design shows. No extra features, settings, labels or states. Ask when unclear.
3. Your books are the home screen. No separate home screen, no tab bar.
4. Made for touch: every tappable control is at least 40 design px tall. Sheets close with a tap outside, Back or a swipe down; no Cancel row.
5. Sheets turn pages, full-screen lists scroll. A reader sheet is at most 60% of the screen in portrait, 80% in landscape.
6. The book stays visible: reader settings sit over the live book.
7. Real type: Allo for the interface; TrueType/OpenType (including variable fonts) for books.
8. Grays, not dither.
9. Quiet, designed moments: boot, sleep and error screens are designed screens.
10. Sentence case everywhere.
11. Fewer settings: one good default over a new option. Reading options live in the reader menu and the control panel, not in Settings.
12. Waiting states: no "Loading" box. Short messages in one fixed spot (the status line), no ellipsis, no full stop, copy about the reader's own things.

---

## 2. Features

### Home and library

| Feature | CP | KO | Status |
|---|---|---|---|
| Library is the home screen, tabs Reading / Unread / Finished | Yes | Yes | ✅ |
| Reading tab: cover carousel, neighbours peek and fade, title, author, "Page X of Y (Z%)" | Yes | Yes | ✅ |
| Unread / Finished as list or grid ("Show books as") | Grid of 3 columns | Grid of 3, or 4 on screens of 6" and up | 🟦 Screen size (assumed, needs OK) |
| Empty tabs (icon, title, line) | Same copy | Same copy | ✅ |
| Welcome screen (no books at all) | "Kaft is an experimental CrossPoint fork…" + "Tap + to start adding books" | "Copy books to the folder X on this device and they show up here." | 🟨 Open: different copy |
| Header: logo, Add books, divider, Settings, control panel last | Yes | Yes | ✅ |
| Add books | File transfer screen: Wi-Fi transfer, hotspot, Calibre, USB drive, OPDS | Sheet: OPDS catalog, Calibre, USB storage (only the ones that exist) | 🟦 Ecosystem (assumed, needs OK) |
| Book sheet (hold a book) | Mark as finished/unread (a Reading book offers both, unread keeps its place), Hide from library, Book details, Remove from device | Same | ✅ (CP on the claude branch, 20 Dec) |
| Hidden books (Settings > Library): tap reads, hold puts it back | Yes | Yes | ✅ (CP on the claude branch, 20 Dec) |
| Remove from device is instant, folder delete asks once | Yes | Yes | ✅ |
| Book details | Title, Author, Status, File name, Language, Series, Book in series, ISBN, ASIN; Information / Chapters switch | Title, Author, Status, Series, Language, Pages, File name, Folder, Size, Description | 🟨 Open: different rows |
| Books folder setting | No (whole SD card) | Yes (Kindle: whole Kindle minus its own folders; loose books moved to a books folder once) | 🟦 Ecosystem (assumed, needs OK) |

### Files

| Feature | CP | KO | Status |
|---|---|---|---|
| Browse files is the first row of Settings | Yes | Yes | ✅ |
| Path bar (breadcrumbs) at the bottom | Yes | Yes | ✅ |
| Hold a file | Delete (trash icon), Rename | Open, Delete (no icon), Rename | 🟨 Open: extra Open row, missing trash icon |

### Reader menu

| Feature | CP | KO | Status |
|---|---|---|---|
| Main menu tiles: Navigation, Font, Spacing & layout, Advanced settings, Add/Remove bookmark, More actions | Yes | Yes (EPUB); PDF/comics swap Font and Spacing for Search in book and Page layout | 🟦 Ecosystem: KO opens PDFs (assumed, needs OK) |
| Navigation: Chapters, Go to %, Bookmarks, Clippings, Sync progress | Yes | Yes | ✅ |
| Go to %: keypad, or a slider in landscape where the keypad doesn't fit (Figma 556:19140) | Yes (Plus, X4 Pro: slider in landscape) | Yes (Kindle: keypad in landscape too) | ✅ Same rule; 🟦 screen size decides |
| Grid: book chosen with buttons shows a ring around the cover (Figma 556:22319) | Yes | No button navigation | 🟦 Hardware |
| End of book: next books as covers, made after the screen shows | Yes | No end screen yet | 🟨 Open |
| Font sheet | Font family, Font size, Font weight, Text anti-aliasing, Focus reading | Font family, Font size, Font weight | 🟨 Open |
| Font family list: Allo first with Kaft mark, "Variable" tag | Yes | Yes | ✅ |
| Spacing & layout | Orientation, Line height, Word and letter spacing, Extra paragraph spacing, Indentation, Alignment, Screen margin, Hyphenation | Same minus letter spacing | 🟦 Ecosystem: KOReader's engine has no letter spacing (assumed) |
| Advanced settings | Status bar, Page turning, Embedded style, Publisher fonts, Image display, Dictionary | Status bar, Page turning, Embedded style, Publisher fonts, Dictionary | 🟨 Open: Image display CP only. Highlights removed from KO (Tim, 20 Dec) |
| Status bar settings: full screen over the live status bar | Yes | Yes | ✅ |
| Page turning > Tap targets: four layouts | Text choices | Picture cards (2:3) | 🟨 Open: which one is the design? |
| Page turning, other rows | Next/Previous page gestures, Long press, Auto page turn (designed sheets) | KOReader's own page turn menu, shown as Kaft rows | 🟨 Open |
| More actions | Three tiles: Screenshot, Page as QR, Clear cache | Rows: Search in book, Book details, Clear cache | 🟨 Open: different actions and different look |
| Sheets page instead of scroll, 60% / 80% cap | Yes | Yes | ✅ |
| Pager in landscape | In the title row | At the bottom, as in portrait | 🟨 Open |
| One set of reader settings for all books | Yes | Yes (reflowable books; PDFs keep their own) | ✅ |

### Text selection

| Feature | CP | KO | Status |
|---|---|---|---|
| Hold a word: toolbar of tiles, two teardrop handles | 3 tiles: Look up, Add clipping, Add bookmark | 6 tiles: Translate, QR code, Highlight, Add note, Dictionary, Search | 🟨 Open: likely partly ecosystem, but the sets should be chosen on purpose |
| Hold one word opens the tiles, not the dictionary | Yes | Yes | ✅ (KO setting removed, Tim, 20 Dec) |

### Control panel

| Feature | CP | KO | Status |
|---|---|---|---|
| Brightness and warmth sliders, warmth button | Yes | Yes | ✅ |
| Auto warmth shown on the warmth row | Disabled row reading "Auto warmth" | Row reads "Auto warmth"; tapping opens the schedule | 🟨 Open: small behaviour difference |
| Tiles | Sleep device, Invert colors, Bluetooth (when built in) | Sleep device, Invert colors, Wi-Fi | 🟦 Hardware/ecosystem (assumed, needs OK) |
| Tile height | Square, a third of the row (98 design px on its screens) | Square on small screens, capped at 98 design px like the reader menu tiles | ✅ (Tim, 20 Dec) |

### Settings

| Group | CP | KO | Status |
|---|---|---|---|
| Root | Browse files, Plugins, System, Display, Controls, Library, Connectivity; version at the bottom | Browse files, Plugins, System, Display, Library, Connectivity; version at the bottom; "Exit Kaft" in the header | 🟨 Open: Controls CP only (Search removed from KO 20 Dec). 🟦 Exit Kaft: ecosystem (an app on a host OS) |
| System | Language, Keyboard layouts, Show hidden files, Show file extensions, Clock, SD card firmware update, About, Clear reading cache, Check for updates | Language, Time, Auto suspend (KOReader's own menus) | 🟦 Ecosystem for updates and firmware. 🟨 Open: the rest |
| Display | Auto warmth, UI font (font, size, weight), Show battery %, Sleep screen, Time to sleep, Restore light on wake, Quick resume on timeout, Refresh frequency, Screen offset | Show battery %, Sleep screen, Auto warmth, Refresh frequency, Scale, Screen offset | 🟨 Open: order differs; see Scale and Sleep screen below |
| Controls | Button mapping, Haptic feedback | No group | 🟦 Hardware for haptics (assumed). 🟨 Open: Kobo and some Kindles have page buttons |
| Library | Show books as, Use book metadata, Hidden books, Refresh library | Show books as, Books folder, Hidden books, Collections, Bookmark browser | 🟨 Open |
| Connectivity | Wi-Fi networks, Bluetooth page turner, CrossPoint sync, OPDS servers, Plugins on/off | Wi-Fi, restore Wi-Fi (KOReader's own menus) | 🟨 Open: OPDS is under Connectivity in CP, under + in the Library in KO |
| Plugins | CrossPoint plugin catalog and Plugin Hub | Reading statistics, Calibre, Export highlights and notes | 🟦 Ecosystem (Tim, 20 Dec) |

### Size of the interface

| Feature | CP | KO | Status |
|---|---|---|---|
| Interface size | Settings > Display > UI font > Size, 75–125%; per-board `uiScale` keeps the same physical size | Settings > Display > Scale, XS–XL (default M); book pages keep their size | 🟦 Screen size (Tim, 20 Dec). 🟨 Open: the name and place differ ("UI font > Size" vs "Scale") |
| UI font from the card, UI text weight | Yes | No (Allo only) | 🟨 Open |
| Screen offset | Yes | Yes (devices that support it) | ✅ |

### Sleep

| Feature | CP | KO | Status |
|---|---|---|---|
| Sleep screen choices | Book cover, Your own picture, Leave the page as it is; Picture size (Show all of it / Fill the screen) | Same, plus Clock (see below) | ✅ (Tim, 20 Dec; CP change waiting for a build). CP's own picture is `/sleep.bmp` or a random one from `/sleep`, KO's is one file you pick: 🟨 Open |
| Sleep screen clock (wakes every minute) | No: the Metalio Plus powers off instead of sleeping | Yes, Kindle only: plain or cut out of the cover, light or dark | 🟦 Hardware (Tim, 20 Dec). CP may add it for devices that can wake (X4 Pro) |
| Kindle with ads on the lock screen | n/a | Row reads "Set by the Kindle" with an explanation | 🟦 Hardware/ecosystem |
| Time to sleep, Restore light on wake, Quick resume | Display settings | KOReader's Auto suspend under System | 🟨 Open |

### Waiting states and messages

| Feature | CP | KO | Status |
|---|---|---|---|
| Status line in the header's status row on list screens | Yes | Yes | ✅ |
| Status line in the reader | Top margin, above the first text line | In the title's place in the status bar | 🟨 Open |
| Waiting copy: no ellipsis, no "Loading", reader words | Rewritten 20 Dec (all languages lose the ellipsis) | KOReader's own messages still have them | ✅ CP (waiting for a build). 🟨 KO |
| Pop-ups become bottom sheets | Option picker and confirmations | All of KOReader's confirmations, lists, messages, pickers, text inputs | ✅ |
| Dimming behind sheets, menus and the control panel | Test patch (20 Dec, not merged): sparse 1-pixel black dots, 1 in 4 above sheets and the reader menu, 1 in 8 below the control panel, pure black and white | Gray veil (30%), kept for now | 🟨 Open: Tim tests the dots on CP devices first, KO follows if he keeps them |
| Message screens (icon, title, line, optional button) | Yes | Empty states only | 🟨 Open: check KO errors |

### Keyboard

| Feature | CP | KO | Status |
|---|---|---|---|
| Kaft keyboard, field with clear button, pressed key flash | Yes | Yes (English layout the same, other languages use the same keys) | ✅ |

### Auto warmth

| Feature | CP | KO | Status |
|---|---|---|---|
| Schedule: day level, night level, starts warmer, warmest from, back to day | Yes, whole hours, 10% steps, plus "Night mode at night" | Yes, whole hours, 5% steps, plus "Night mode at night" | 🟨 Open: steps. Night mode row in both (CP on the claude branch, 20 Dec) |
| Devices without warm light | Hidden | "Auto night mode" (turns night mode on and off) | 🟦 Hardware (assumed, needs OK) |
| Needs a set clock | Yes, synced over Wi-Fi | Host OS clock | 🟦 Hardware |

### Fonts and assets

| Feature | CP | KO | Status |
|---|---|---|---|
| Interface font | Allo 1.2.5, variable (wght 400–700), opsz 14, ROND 100 | Allo Round 1.2.5, four static weights (400, 500, 600, 700), opsz 14, ROND 100 | ✅ same release (Tim, 20 Dec; changes waiting to be applied). Variable vs static is 🟦 ecosystem: KOReader's interface text takes one font file per weight |
| Built-in book font | Allo 1.2.5 (same bytes as the interface font) | Allo Variable 1.2.5, the full release file | ✅ |
| Variable fonts for books | Yes: `fvar` read at scan, "Variable" tag, weight from the wght axis | Yes: "Variable" tag; KOReader's engine sets the wght axis | ✅ |
| Icons from Figma | `assets/kaft/` | `resources/kaft/icons/` | ✅ (no shared source, see audit) |

### Formats, devices, releases

| Feature | CP | KO | Status |
|---|---|---|---|
| Book formats | EPUB and text; no XTC (Tim's call) | Everything KOReader opens (EPUB, PDF, CBZ, FB2, …) | 🟦 Ecosystem |
| Devices | Metalio E-Ink 4 Plus; Xteink X4 Pro experimental | Kindle tested (Paperwhite 12); Kobo, PocketBook, reMarkable, Android, desktop packaged | 🟦 Ecosystem |
| Languages | Every CrossPoint language; Allo-unsupported ones listed apart | English only | 🟨 Open |
| Updates | Kaft's own OTA from GitHub releases | Install a newer package; KOReader's updates warned against | 🟦 Ecosystem |
| Version names | 1.1.0 | alpha-1, alpha-2 | 🟨 Open: two numbering schemes |

---

### Screen refresh and speed

| Feature | CP | KO | Status |
|---|---|---|---|
| Full refresh while reading | Refresh frequency setting | Refresh frequency setting; on REAGL Kindles (Paperwhite 12 and other recent Kindles) the default is Never and pages with images don't flash, like the Kindle's own reader. Opening a book and going back to the library use REAGL there too, without a flash | 🟦 Hardware (KO 7d706d1, Tim, 20 Dec) |
| Menus and screens without flashing | Panel waveforms tuned per device | B&W MTK Kindles use GL16 for menus and screens in day mode (KOReader leaves it to the driver, which flashes grays) | 🟦 Hardware (KO 7d706d1, Tim, 20 Dec) |
| Unused plugins left out | n/a | 18 KOReader plugins Kaft never shows are not loaded (plus the keyboard plugin on Kindle); turning one on in KOReader's plugin list brings it back | 🟦 Ecosystem (KO 7d706d1, Tim, 20 Dec) |

## 3. Deliberate exceptions so far

Confirmed by Tim (20 Dec 2026):

1. **Sleep screen clock** on KO (Kindle), not on CP's Metalio Plus: the Plus powers off. Hardware.
2. **Scale**: KO's XS–XL scale, because KOReader runs on screens of very different sizes. Screen size.
3. **Plugins**: each fork shows its own system. Ecosystem.

Everything marked "assumed, needs OK" above looks like one of the three reasons
but has not been confirmed.
