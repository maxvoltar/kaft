"""Rewrite the Downloads section of README.md from the newest release of each fork."""
import json
import os
import re
import sys
import urllib.request

OWNER = "maxvoltar"
README = os.path.join(os.path.dirname(__file__), "..", "README.md")
START = "<!-- downloads:start -->"
END = "<!-- downloads:end -->"

# (fork, title, install guide, [(asset name part, device label)]) in display order.
# Assets that match no part are still listed, by file name.
FORKS = [
    ("kaft-crosspoint", "Kaft for CrossPoint",
     "https://github.com/maxvoltar/kaft-crosspoint#install", [
         ("metalio_eink4_plus", "Metalio E-Ink 4 Plus"),
         ("x4pro", "Xteink X4 Pro (experimental)"),
     ]),
    ("kaft-koreader", "Kaft for KOReader",
     "https://github.com/maxvoltar/kaft-koreader#install", [
         ("kindlehf", "Kindle with firmware 5.16.3 or newer"),
         ("kindlepw2", "Kindle Paperwhite 2 and newer, older firmware"),
         ("kindle-", "Kindle Touch and the first Paperwhite"),
         ("kobov5", "Kobo with firmware 5"),
         ("kobo-", "Kobo"),
         ("pocketbookhf", "PocketBook Verta, Verta Color and InkPad One"),
         ("pocketbook-", "PocketBook"),
         ("remarkable-aarch64", "reMarkable Paper Pro, Paper Pro Move and Pure"),
         ("remarkable-", "reMarkable 1 and 2"),
         ("cervantes", "Cervantes"),
         ("bookeen", "Bookeen"),
         ("android-arm64", "Android (most devices)"),
         ("android-arm-", "Android (older devices)"),
         ("android-x86_64", "Android (x86_64)"),
         ("android-x86-", "Android (x86)"),
         ("macos-11.0-arm64", "Mac with Apple silicon"),
         ("macos-10.15-x86_64", "Mac with Intel"),
         ("linux-x86_64", "Linux (Intel or AMD)"),
         ("linux-amd64", "Linux (Intel or AMD)"),
         ("linux-aarch64", "Linux (64-bit ARM)"),
         ("linux-arm64", "Linux (64-bit ARM)"),
         ("linux-armhf", "Linux (32-bit ARM)"),
     ]),
]
SKIP = re.compile(r"^LICENSE")


def get(url):
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json"})
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req) as r:
        return json.load(r)


def ext(name):
    return next(e for e in (".AppImage", ".deb", ".tar.xz", name) if name.endswith(e)).lstrip(".")


def section(repo, title, guide, devices):
    releases = [r for r in get(f"https://api.github.com/repos/{OWNER}/{repo}/releases?per_page=10")
                if not r["draft"]]
    if not releases:
        return f"### {title}\n\nNo release yet.\n"
    rel = releases[0]
    kind = " (pre-release)" if rel["prerelease"] else ""
    date = rel["published_at"][:10]
    rows = {}
    for asset in rel["assets"]:
        name = asset["name"]
        if SKIP.match(name):
            continue
        label = next((d for part, d in devices if part in name), name)
        rows.setdefault(label, []).append((name, asset["browser_download_url"]))
    order = [d for _, d in devices]
    labels = sorted(rows, key=lambda d: order.index(d) if d in order else len(order))
    lines = [f"### {title}", "",
             f"[{rel['name'] or rel['tag_name']}]({rel['html_url']}){kind}, {date}. "
             f"[How to install]({guide}).", "",
             "| Device | Download |", "|---|---|"]
    for d in labels:
        # Several files for one device (Linux): name them by type, not by full file name.
        links = [f"[{ext(n) if len(rows[d]) > 1 else n}]({u})" for n, u in rows[d]]
        lines.append(f"| {d} | {' · '.join(links)} |")
    return "\n".join(lines) + "\n"


def main():
    body = "\n".join(section(*f) for f in FORKS)
    with open(README, encoding="utf-8") as f:
        text = f.read()
    if START not in text or END not in text:
        sys.exit("README.md has no downloads markers")
    new = re.sub(re.escape(START) + ".*?" + re.escape(END),
                 lambda _: f"{START}\n{body}{END}", text, flags=re.S)
    if new != text:
        with open(README, "w", encoding="utf-8") as f:
            f.write(new)
        print("README.md updated")
    else:
        print("README.md already current")


if __name__ == "__main__":
    main()
