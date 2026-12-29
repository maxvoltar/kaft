"""Rewrite the Downloads section of README.md from the newest releases, as one list of readers."""
import json
import os
import re
import sys
import urllib.request

OWNER = "maxvoltar"
README = os.path.join(os.path.dirname(__file__), "..", "README.md")
START = "<!-- downloads:start -->"
END = "<!-- downloads:end -->"

YES, NO = "Yes", "Not yet"
# (fork, [(part of the file name, reader, tried on a real one)]) in display order.
# Files that match no part are still listed, by file name.
FORKS = [
    ("kaft-crosspoint", [
        ("metalio_eink4_plus", "Metalio E-Ink 4 Plus", YES),
        ("x4pro", "Xteink X4 Pro", YES),
        ("metalio_eink4.", "Metalio E-Ink 4", NO),
        ("eego_a4", "EEGO Reader A4", NO),
        ("papermono", "M5Stack Paper Mono", NO),
        ("picco", "BOOX Picco", NO),
        ("sticky", "Seeed reTerminal Sticky", NO),
    ]),
    ("kaft-koreader", [
        ("kindlehf", "Kindle with firmware 5.16.3 or newer", "Yes, on a Paperwhite (12th generation)"),
        ("kindlepw2", "Kindle Paperwhite 2 and newer, with older firmware", NO),
        ("kindle-", "Kindle Touch and the first Paperwhite", NO),
        ("kobo-", "Kobo with a software version starting with 4", NO),
        ("kobov5", "Kobo with a software version starting with 5", NO),
        ("pocketbookhf", "PocketBook Verta, Verta Color and InkPad One", NO),
        ("pocketbook-", "Other PocketBooks", NO),
        ("remarkable-aarch64", "reMarkable Paper Pro, Paper Pro Move and Pure", NO),
        ("remarkable-", "reMarkable 1 and 2", NO),
        ("cervantes", "Cervantes", NO),
        ("bookeen", "Bookeen", NO),
        ("android-arm64", "Android, most devices", NO),
        ("android-arm-", "Android, older devices", NO),
        ("android-x86_64", "Android with an Intel or AMD chip", NO),
        ("android-x86-", "Android with an older Intel or AMD chip", NO),
        ("macos-11.0-arm64", "Mac with Apple silicon", NO),
        ("macos-10.15-x86_64", "Mac with Intel", NO),
        ("linux-x86_64", "Linux on Intel or AMD", NO),
        ("linux-amd64", "Linux on Intel or AMD", NO),
        ("linux-aarch64", "Linux on 64-bit ARM", NO),
        ("linux-arm64", "Linux on 64-bit ARM", NO),
        ("linux-armhf", "Linux on 32-bit ARM", NO),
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


def section(repo, devices):
    """Table rows for the newest release of one fork."""
    releases = [r for r in get(f"https://api.github.com/repos/{OWNER}/{repo}/releases?per_page=10")
                # A new release has no files until its build is done.
                if not r["draft"] and any(not SKIP.match(a["name"]) for a in r["assets"])]
    if not releases:
        return []
    rel = releases[0]
    version = rel["tag_name"].replace("-", " ") + (" (test version)" if rel["prerelease"] else "")
    rows = {}
    for asset in rel["assets"]:
        name = asset["name"]
        if SKIP.match(name):
            continue
        reader, tried = next(((d, t) for part, d, t in devices if part in name), (name, NO))
        rows.setdefault((reader, tried), []).append((name, asset["browser_download_url"]))
    order = [d for _, d, _ in devices]
    lines = []
    for reader, tried in sorted(rows, key=lambda k: order.index(k[0]) if k[0] in order else len(order)):
        files = rows[(reader, tried)]
        # Several files for one reader (Linux): name them by type.
        if len(files) > 1:
            links = " · ".join(f"[{ext(n)}]({u})" for n, u in files)
        else:
            links = f"[Download]({files[0][1]})"
        lines.append(f"| {reader} | {links} | [{version}]({rel['html_url']}) | {tried} | "
                     f"[Steps](https://github.com/{OWNER}/{repo}#install) |")
    return lines


def main():
    head = ["| Your reader | File | Version | Tried on a real one | Install |", "|---|---|---|---|---|"]
    body = "\n".join(head + [row for f in FORKS for row in section(*f)]) + "\n"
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
