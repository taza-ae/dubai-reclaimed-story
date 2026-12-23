#!/usr/bin/env python3
"""Download the source files of the story from the four public Taza repositories, at pinned commits.

    python scripts/fetch_sources.py           # download what is missing, check every file against sources/LOCK.json
    python scripts/fetch_sources.py --update  # re-download everything and rewrite the lock (after changing PINS)

Nothing else feeds the story: every figure and every picture on the page is made from these files by
scripts/build.py. Standard library only.
"""
import hashlib, json, os, sys, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "sources")
LOCK = os.path.join(SRC, "LOCK.json")

# repository -> (commit, files)
PINS = {
    "dubai-coastline": ("2fcc3593ee03db22c18b268de5df7ec730b8e9f2", [
        "land_added.csv", "zones.geojson", "scenes.csv",
        "coastline/1984.geojson", "coastline/2026.geojson",
    ]),
    "dubai-islands": ("81e9e6ef8bcbec55ce2fe32bcc83866008e3dad5", [
        "data/islands.csv", "data/counts.csv", "data/rise.csv", "data/not_measured.csv",
    ]),
    "dubai-from-space": ("b7e9a53c0264ebe08dd89fc8ee081ac3f9865988", [
        "data/green_by_year.csv", "data/built_by_epoch.csv", "data/threshold_sensitivity.csv",
        "docs/years/1984.webp", "docs/years/1990.webp", "docs/years/2000.webp", "docs/years/2010.webp",
        "docs/years/2020.webp", "docs/years/2026.webp", "docs/green/1984.png", "docs/green/2026.png",
    ]),
    "taza-demos": ("7317677fffaa54362a2e278e24a1cc1ec024e40c", [
        "demos/coastline/data/coast.bin", "demos/coastline/data/coast.json",
    ]),
}


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def main():
    update = "--update" in sys.argv
    lock = {} if update or not os.path.exists(LOCK) else json.load(open(LOCK))
    bad = []
    for repo, (commit, files) in PINS.items():
        for name in files:
            key = f"{repo}/{name}"
            path = os.path.join(SRC, repo, name)
            if update or not os.path.exists(path):
                url = f"https://raw.githubusercontent.com/taza-ae/{repo}/{commit}/{name}"
                os.makedirs(os.path.dirname(path), exist_ok=True)
                with urllib.request.urlopen(url, timeout=60) as r, open(path, "wb") as f:
                    f.write(r.read())
                print("fetched", key)
            got = sha(path)
            want = lock.get(key, {}).get("sha256")
            if want is None:
                lock[key] = {"commit": commit, "sha256": got, "bytes": os.path.getsize(path)}
            elif want != got:
                bad.append(key)
    if bad:
        sys.exit("changed since the lock was written: " + ", ".join(bad))
    with open(LOCK, "w") as f:
        json.dump(lock, f, indent=1, sort_keys=True)
        f.write("\n")
    print(len(lock), "source files match", os.path.relpath(LOCK, ROOT))


if __name__ == "__main__":
    main()
