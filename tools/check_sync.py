#!/usr/bin/env python3
"""Compare the published root and combined metadata with catalog/, over HTTPS.

    python3 tools/check_sync.py                 # fail on any difference
    python3 tools/check_sync.py --allow-behind  # fail only if the bucket is ahead

Every sync that changes data rewrites the root catalog.json (its `updated`)
and the combined collections, so these few documents show whether the bucket
holds a sync that git lacks. "Ahead" means a published `updated` is newer
than the one in git: a sync published and failed to commit. "Behind" is the
normal state just before a publish. No credentials needed, and four requests
instead of one per file of a catalog with thousands of documents.
"""
from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from publish import load_config  # noqa: E402

WATCHED = ["catalog.json", "combined/catalog.json",
           "combined/observed-events/collection.json",
           "combined/built-up-damage/collection.json",
           "combined/areas-of-interest/collection.json"]


def fetch(url: str) -> bytes | None:
    req = urllib.request.Request(url, headers={"User-Agent": "copernicus-ems-check-sync"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.read()
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return None
        raise


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--allow-behind", action="store_true")
    args = ap.parse_args()
    config = load_config()
    base = config["public_base"].rstrip("/")
    pub = ROOT / config["publish_dir"]
    differ, ahead = [], []
    for rel in WATCHED:
        path = pub / rel
        if not path.exists():
            continue
        remote = fetch(f"{base}/{rel}")
        if remote == path.read_bytes():
            continue
        differ.append(rel)
        if remote is not None:
            r_upd = json.loads(remote).get("updated") or ""
            l_upd = json.loads(path.read_text()).get("updated") or ""
            if r_upd > l_upd:
                ahead.append(f"{rel} (bucket {r_upd}, git {l_upd})")
    for a in ahead:
        print(f"AHEAD  {a}")
    for d in differ:
        print(f"differs  {d}")
    if ahead:
        print("The bucket holds a newer sync than git. Commit the sync run's metadata first.")
        return 1
    if differ and not args.allow_behind:
        print(f"{len(differ)} watched document(s) differ from git")
        return 1
    print("bucket and git agree" if not differ else f"{len(differ)} watched document(s) to publish")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
