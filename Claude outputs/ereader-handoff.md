# Custom e-reader software: handoff brief

Context from a planning conversation on 2026-11-21. Paste this as the first message of a new Claude Code session, or save it in the project folder.

## Who and how to work

- Tim is a designer, not a developer. Explain in plain language, lead with what it means for him, and give any steps he must do as numbered steps that say where to do them.
- Build exactly what is asked. If something is left open, do the smallest version that works and ask about the open part in one line.

## Goal

A reading device where Tim never sees a screen he did not design. Booting the maker's software and launching his app once is acceptable; after that, "home" must always be his software.

## Decision so far

Make a fully redesigned fork of KOReader (open-source reading app, written in Lua). Tim finds its engine solid and its interface and UX unacceptable, so the work is a complete redesign of the screens on top of the existing engine.

One fork runs on both candidate devices, so hardware does not need to be chosen before design starts.

## Required features

1. Add books over USB (or memory card where the device has one)
2. Browse the library, with cover previews
3. Open and read a book, with customisable typography
4. Daily reading stats
5. Current book's cover on the lock screen
6. Brightness and warmth controls inside the app, so he never leaves it

## Hardware (6-inch is a must, warm front light required)

| | Kobo Clara BW | Boox Go 6 Gen II |
|---|---|---|
| Screen | 1072 x 1448, recessed | 1072 x 1448, flush |
| System | Kobo's Linux | Android 11 |
| Memory card | No | Yes (microSD) |
| Leftover maker screens | Startup logo only | Startup, power-off dialog, system pop-ups, swipe-down panel, keyboard |
| Lock screen | Drawn by the app | Boox draws it; app overwrites the image file it shows |

No device has been bought yet.

## Known risks to check first

- Kobo firmware 5.x: NickelMenu (the usual way to launch third-party software) does not work on it, and some Clara BW units sold in Europe reportedly ship with it. KOReader publishes a separate build for 5.x. How to launch a custom app on 5.x is unconfirmed.
- Boox light control from KOReader is per-model and may not work out of the box on the Go 6 Gen II.
- Boox does not appear as a drive on a Mac without a helper app; the memory card is the easier route.
- Android "kiosk mode" might hide Boox's swipe-down panel and pop-ups. Untested on Boox.
- Kobo's startup script can be edited to boot straight into the app, skipping the one-time launch. A firmware update would undo it.

## First step

Get KOReader's Mac emulator running so screens can be designed before any device is bought.

- Source: https://github.com/koreader/koreader (build instructions in doc/Building.md)
- Commands: `./kodev fetch-thirdparty`, `./kodev build`, `./kodev run`
- Set the window to 1072 wide, 1448 high, 300 DPI with the `-w`, `-h` and `-d` options
- The project's notes warn that rebuilding on a Mac can misbehave; `--no-build` on `run` avoids re-running the build

The emulator does not show e-ink refresh, true physical size, the front light, sleep and lock screens, or USB transfer. Those need a real device.

## Not yet decided

- Which device to buy
- Fork name, and where the code lives
- Whether Wi-Fi features stay or the device is deliberately offline
- Design direction for the library, reader, stats and lock screens
