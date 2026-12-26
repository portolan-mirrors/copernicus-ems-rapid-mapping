#!/usr/bin/env python3
"""Keep the mirror in step with the public Copernicus EMS Rapid Mapping activations.

    python3 tools/sync.py --work DIR [--only EMSR940,...] [--force] [--dry-run]

The probe is cheap: `public-activations-info` lists every public activation
with its `lastUpdate`, in three API pages. Most days nothing moved and the run
stops there.

1. List the activations. An activation is due when it is new, or when its
   `lastUpdate` differs from manifest/activations/<code>.json (--force with
   --only makes the named ones due).
2. For each due activation, read its detail (one request) and write the new
   record. If the set of delivered packages (download path and version id)
   is unchanged, only its metadata changes. Otherwise download the new
   packages to DIR/zips/<code>/.
3. Rebuild the activations whose packages changed: tools/stage.py,
   tools/tile.py, and the combined collections incrementally (the current
   combined GeoParquet is read from the bucket, the rows of the rebuilt
   activations are replaced; tools/combine.py --incremental).
4. Archive: the GeoParquet the bucket serves for each rebuilt collection is
   downloaded, checked against the `file:checksum` in its collection.json,
   and staged as <collection>/versions/<label>.parquet under
   DIR/stage-archive, where <label> is the UTC date of the build it held.
   An archive is never overwritten: a second label on one date gets `-2`.
5. Thumbnails of the rebuilt collections (tools/thumbnail.py, when a
   chiitiler server answers; otherwise the previous images stay), then
   tools/make_catalog.py with the rebuilt files and the archives.

Writes `changed=` to $GITHUB_OUTPUT: `false`, `metadata` (publish and commit
metadata only) or `true` (archives, then data from DIR/publish, then
metadata). A new activation is mirrored automatically: every activation is
the same EMS product from the same publisher under the same terms, and an
activation the API marks `sensitive` is skipped (tools/fetch.py).
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import shutil
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ems  # noqa: E402
import fetch  # noqa: E402
import layout  # noqa: E402
from combine import COMBINED  # noqa: E402

ROOT = ems.ROOT
CATALOG = ROOT / "catalog"
PY = sys.executable


def packages(rec: dict) -> set[tuple[str, str]]:
    return {(p["downloadPath"], (p.get("version") or {}).get("uuid") or "")
            for _a, p in layout.delivered(rec)}


def run(*args: str) -> None:
    print("+", " ".join(args), flush=True)
    subprocess.run(args, check=True, cwd=ROOT)


def sha_multihash(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return "1220" + h.hexdigest()


def download(url: str, dest: Path) -> bool:
    """Public bucket read over HTTPS; False on 404."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(url, headers={"User-Agent": ems.USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=600) as r, open(dest, "wb") as f:
            shutil.copyfileobj(r, f)
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return False
        raise
    return True


def archive(cid_path: str, cid: str, stage: Path) -> dict | None:
    """Stage the served GeoParquet of one collection as an archived version."""
    cpath = CATALOG / cid_path / "collection.json"
    if not cpath.exists():
        return None  # a new collection: nothing to archive
    coll = json.loads(cpath.read_text())
    want = coll["assets"]["data"]["file:checksum"]
    base = coll["updated"][:10]
    taken = {k[len("version-"):] for k in coll["assets"] if k.startswith("version-")}
    label, i = base, 2
    while label in taken:
        label, i = f"{base}-{i}", i + 1
    dest = stage / cid_path / "versions" / f"{label}.parquet"
    if not download(f"{ems.PUBLIC_BASE}/{cid_path}/{cid}.parquet", dest):
        raise SystemExit(f"{cid}: the bucket does not serve {cid}.parquet")
    got = sha_multihash(dest)
    if got != want:
        raise SystemExit(f"{cid}: the served GeoParquet does not match file:checksum in "
                         f"collection.json ({got} != {want}). Something outside the sync "
                         f"wrote to the bucket: find it before you continue.")
    return {"collection": cid, "label": label, "path": str(dest)}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True, type=Path)
    ap.add_argument("--only", default="")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--chiitiler-port", type=int, default=int(os.environ.get("CHIITILER_PORT", 13654)))
    args = ap.parse_args()
    only = {c.strip().upper() for c in args.only.split(",") if c.strip()}
    work = args.work.resolve()
    publish = work / "publish"
    stage_archive = work / "stage-archive"

    infos = fetch.list_activations()
    due = []
    for info in sorted(infos, key=lambda i: int(i["code"][4:])):
        code = info["code"]
        if only and code not in only:
            continue
        path = ems.MANIFEST / f"{code}.json"
        old = json.loads(path.read_text()) if path.exists() else None
        if old is None or old.get("lastUpdate") != info["lastUpdate"] or (args.force and only):
            due.append((info, old))
    print(f"{len(infos)} public activations, {len(due)} due: "
          + ", ".join(i["code"] for i, _o in due), flush=True)
    out = os.environ.get("GITHUB_OUTPUT")

    def emit(changed: str, codes=()) -> None:
        print(f"changed={changed}")
        if out:
            with open(out, "a") as f:
                f.write(f"changed={changed}\nactivations={','.join(codes)}\n")

    if args.dry_run or not due:
        emit("false")
        return 0

    rebuild, meta_only = [], []
    skipped = json.loads(fetch.SKIPPED.read_text()) if fetch.SKIPPED.exists() else {}
    for info, old in due:
        code = info["code"]
        try:
            detail = ems.get_json(ems.DETAIL_URL.format(code=code))["results"][0]
        except urllib.error.HTTPError as exc:
            print(f"{code}: detail answered HTTP {exc.code}; skipped", flush=True)
            skipped[code] = f"detail request answered HTTP {exc.code}"
            continue
        rec = fetch.slim(detail, info)
        if rec["sensitive"]:
            print(f"{code}: marked sensitive; skipped", flush=True)
            skipped[code] = "the API marks the activation sensitive"
            continue
        (ems.MANIFEST / f"{code}.json").write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n")
        if old is None or packages(rec) != packages(old) or args.force:
            if packages(rec) or old is not None:
                rebuild.append(code)
            else:
                meta_only.append(code)  # a new activation with no product yet
        else:
            meta_only.append(code)
    fetch.SKIPPED.write_text(json.dumps(dict(sorted(skipped.items())), indent=1) + "\n")
    print(f"rebuild: {rebuild}; metadata only: {meta_only}", flush=True)
    if not rebuild:
        run(PY, "-I", "tools/make_catalog.py")
        emit("metadata", meta_only)
        return 0

    codes = ",".join(rebuild)
    run(PY, "-I", "tools/fetch.py", "--work", str(work), "--only", codes)
    before = {json.loads(p.read_text())["collection"]: json.loads(p.read_text())
              for p in layout.COLLECTIONS.glob("*.json")
              if json.loads(p.read_text())["activation"] in rebuild}
    run(PY, "-I", "tools/stage.py", "--work", str(work), "--out", str(publish),
        "--only", codes, "--jobs", "2")
    after = [json.loads(p.read_text()) for p in layout.COLLECTIONS.glob("*.json")
             if json.loads(p.read_text())["activation"] in rebuild]
    # Archive what the bucket serves for every collection that is replaced,
    # before any new file is staged for upload.
    archives = []
    kept = {r["collection"] for r in after}
    for cid, rec in before.items():
        if cid not in kept:
            continue  # a dropped family keeps its last files in the bucket
        a = archive(rec["path"], cid, stage_archive)
        if a:
            archives.append(a)
    (work / "archives.json").write_text(json.dumps(archives, indent=1) + "\n")
    ids = [r["collection"] for r in after]
    if ids:
        run(PY, "-I", "tools/tile.py", "--out", str(publish), "--only", ",".join(ids), "--jobs", "2")
    # Combined collections: the served file, with the rebuilt activations replaced.
    for cid in COMBINED:
        dest = publish / "combined" / cid / f"{cid}.parquet"
        if not dest.exists() and not download(f"{ems.PUBLIC_BASE}/combined/{cid}/{cid}.parquet", dest):
            raise SystemExit(f"combined/{cid}: not served; run a full build")
    run(PY, "-I", "tools/combine.py", "--out", str(publish), "--incremental", codes)
    run(PY, "-I", "tools/tile.py", "--out", str(publish), "--only", ",".join(COMBINED), "--jobs", "1")
    # Metadata first (the thumbnails read the styles), then thumbnails, then
    # metadata again with the new images' sizes and checksums.
    run(PY, "-I", "tools/make_catalog.py", "--data-dir", str(publish),
        "--archives", str(work / "archives.json"))
    try:
        urllib.request.urlopen(f"http://localhost:{args.chiitiler_port}/health", timeout=10)
        subprocess.run([PY, "-I", "tools/thumbnail.py", "--data-dir", str(publish),
                        "--port", str(args.chiitiler_port), "--only", ",".join([*ids, *COMBINED])],
                       cwd=ROOT)  # a failed render keeps the previous image
    except OSError:
        print("no chiitiler server: the previous thumbnails stay", flush=True)
    run(PY, "-I", "tools/make_catalog.py", "--data-dir", str(publish),
        "--archives", str(work / "archives.json"))
    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    print(f"synced {len(rebuild)} activations at {stamp}", flush=True)
    emit("true", [*rebuild, *meta_only])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
