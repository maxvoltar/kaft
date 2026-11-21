# Puts Homebrew's newer tools ahead of the older ones macOS ships. Sourced by the kaft scripts.
BREW_PREFIX="$(brew --prefix)"
export PATH="${BREW_PREFIX}/bin:${BREW_PREFIX}/opt/findutils/libexec/gnubin:${BREW_PREFIX}/opt/gnu-getopt/bin:${BREW_PREFIX}/opt/make/libexec/gnubin:${BREW_PREFIX}/opt/util-linux/bin:${PATH}"
