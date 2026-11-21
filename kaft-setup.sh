#!/bin/bash
# One-time setup for the Kaft Mac preview: installs build tools with Homebrew, then builds.
# Run from Terminal:  cd ~/Code/kaft && ./kaft-setup.sh
set -e
cd "$(dirname "$0")"

if ! command -v brew >/dev/null 2>&1; then
  echo "Homebrew is not installed (or not on your PATH). Install it from https://brew.sh and run this again."
  exit 1
fi
if ! xcode-select -p >/dev/null 2>&1; then
  echo "Apple's command line tools are missing. Run: xcode-select --install   then run this again."
  exit 1
fi

echo "==> Installing build tools with Homebrew"
brew install autoconf automake bash binutils cmake coreutils findutils \
  gettext gnu-getopt libtool make meson nasm ninja pkgconf sdl3 util-linux

. ./kaft-env.sh

echo "==> Building the preview (the first build takes a long time)"
./kodev build

echo "==> Done. Open the preview with: ./kaft-preview.sh"
