#!/usr/bin/env python3
"""Read the public Rapid Mapping activations and download their vector packages.

    python3 tools/fetch.py --work DIR [--only EMSR939,EMSR940] [--no-download] [--dry-run]

1. Pages `public-activations-info` (about three requests) and compares each
   activation's `lastUpdate` with the record in manifest/activations/.
2. Reads `public-activations/?code=` only for an activation that is new or
   whose `lastUpdate` moved, and writes its slim record to
   manifest/activations/<code>.json.
3. Downloads the zip of each delivered product (version status `F`) to
   DIR/zips/<code>/, unless that file is already there.

Every request goes through ems.get(): one at a time, at most one a second,
with backoff. Prints a JSON summary on the last line: the codes that changed.

Skipped, by design: an activation the API marks `sensitive`, a product with
no download path, and any request the backend answers with 401 or 403 (a
login wall or a dissemination restriction). They are listed in
manifest/skipped.json with the reason and, for an activation, the
`lastUpdate` seen; a skipped activation is tried again only when its
`lastUpdate` moves.
"""
from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ems  # noqa: E402

SKIPPED = ems.ROOT / "manifest" / "skipped.json"
PRODUCT_KEYS = ("id", "type", "monitoring", "monitoringNumber", "feasible", "mapsCount",
                "expectedDelivery", "downloadPath", "version", "stats")
IMAGE_KEYS = ("new", "sensorType", "resolutionClass", "sensorName", "acquisitionTime")


def list_activations() -> list[dict]:
    url = f"{ems.LIST_URL}?limit=100&offset=0"
    out: list[dict] = []
    while url:
        page = ems.get_json(url)
        out += page["results"]
        url = page.get("next")
    if len(out) != page["count"]:
        raise SystemExit(f"listed {len(out)} activations, API count {page['count']}")
    return out


def slim(detail: dict, info: dict) -> dict:
    """The fields of one activation the catalog uses, in a stable order."""
    aois = []
    for a in sorted(detail["aois"], key=lambda a: a["number"]):
        prods = []
        for p in sorted(a["products"], key=lambda p: p["id"]):
            rec = {k: p.get(k) for k in PRODUCT_KEYS}
            rec["layers"] = sorted(l["name"].rsplit("/", 1)[-1] for l in p.get("layers", [])
                                   if l.get("format") != "cog")
            rec["images"] = [{k: i.get(k) for k in IMAGE_KEYS} for i in p.get("images", [])]
            prods.append(rec)
        aois.append({"number": a["number"], "name": a["name"], "extent": a.get("extent"),
                     "products": prods})
    countries = detail.get("countries") or []
    countries = [c["name"] if isinstance(c, dict) else c for c in countries]
    return {
        "code": detail["code"],
        "name": detail["name"],
        "category": detail["category"],
        "subCategory": detail.get("subCategory"),
        "reason": detail.get("reason"),
        "activator": detail.get("activator"),
        "eventTime": detail.get("eventTime"),
        "activationTime": detail.get("activationTime"),
        "lastUpdate": info["lastUpdate"],
        "closed": detail.get("closed"),
        "sensitive": detail.get("sensitive"),
        "gdacsId": detail.get("gdacsId"),
        "continent": detail.get("continent"),
        "countries": countries,
        "centroid": detail.get("centroid"),
        "extent": detail.get("extent"),
        "reportLink": detail.get("reportLink"),
        "charterNumber": detail.get("charterNumber"),
        "charterUrl": detail.get("charterUrl"),
        "stats": detail.get("stats"),
        "aois": aois,
    }


# Answers that mean "not for you", not "try later". Only these suppress a
# retry until `lastUpdate` moves; a 429 or 5xx that outlived the backoff
# leaves the activation due on the next run.
REFUSALS = {401, 403, 404, 410}


def skip_seen(skipped: dict, code: str, info: dict) -> bool:
    """True when the activation was refused or restricted at this same
    `lastUpdate`, and nothing of it is still mirrored that must be withdrawn."""
    entry = skipped.get(code)
    if not (isinstance(entry, dict) and entry.get("lastUpdate") == info["lastUpdate"]):
        return False
    return not (entry.get("sensitive") and (ems.MANIFEST / f"{code}.json").exists())


def record_refusal(skipped: dict, code: str, info: dict, status: int) -> None:
    entry = {"reason": f"detail request answered HTTP {status}"}
    if status in REFUSALS:
        entry["lastUpdate"] = info["lastUpdate"]
    skipped[code] = entry


def record_sensitive(skipped: dict, code: str, info: dict) -> None:
    skipped[code] = {"reason": "the API marks the activation sensitive",
                     "lastUpdate": info["lastUpdate"], "sensitive": True}


def withdraw(code: str) -> list[str]:
    """Drop a mirrored activation that EMS now restricts from the manifest.

    Returns the bucket prefixes that a maintainer must delete by hand
    (publishing never deletes): the activation directory, which holds its
    metadata and every current or dropped family, and any collection path
    outside it.
    """
    import layout
    prefixes = []
    rpath = ems.MANIFEST / f"{code}.json"
    if rpath.exists():
        prefixes.append(layout.activation_dir(json.loads(rpath.read_text())).as_posix())
    for p in sorted(layout.COLLECTIONS.glob(f"{code.lower()}-*.json")):
        path = json.loads(p.read_text())["path"]
        if not any(path == d or path.startswith(d + "/") for d in prefixes):
            prefixes.append(path)
        p.unlink()
    rpath.unlink(missing_ok=True)
    return prefixes


def delivered(rec: dict):
    """(aoi, product) for each product with a downloadable package."""
    for a in rec["aois"]:
        for p in a["products"]:
            if p["downloadPath"] and (p.get("version") or {}).get("statusCode") == "F":
                yield a, p


def zip_ok(path: Path) -> bool:
    try:
        with zipfile.ZipFile(path) as z:
            return z.testzip() is None
    except (zipfile.BadZipFile, OSError):
        return False


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True, type=Path)
    ap.add_argument("--only", default="", help="comma-separated activation codes")
    ap.add_argument("--no-download", action="store_true")
    ap.add_argument("--dry-run", action="store_true", help="report changes, write nothing")
    args = ap.parse_args()
    only = {c.strip().upper() for c in args.only.split(",") if c.strip()}

    ems.MANIFEST.mkdir(parents=True, exist_ok=True)
    skipped = json.loads(SKIPPED.read_text()) if SKIPPED.exists() else {}
    infos = list_activations()
    print(f"{len(infos)} public activations", flush=True)
    changed = []
    for info in sorted(infos, key=lambda i: i["code"]):
        code = info["code"]
        if only and code not in only:
            continue
        path = ems.MANIFEST / f"{code}.json"
        old = json.loads(path.read_text()) if path.exists() else None
        if old and old.get("lastUpdate") == info["lastUpdate"]:
            continue
        if skip_seen(skipped, code, info):
            continue
        changed.append(code)
        print(f"{code}: {'new' if old is None else 'updated ' + info['lastUpdate']}", flush=True)
        if args.dry_run:
            continue
        try:
            detail = ems.get_json(ems.DETAIL_URL.format(code=code))["results"][0]
        except urllib.error.HTTPError as exc:
            record_refusal(skipped, code, info, exc.code)
            continue
        rec = slim(detail, info)
        if rec["sensitive"]:
            record_sensitive(skipped, code, info)
            for prefix in withdraw(code):
                print(f"WITHDRAWN {code}: delete {ems.PUBLIC_BASE}/{prefix}/ by hand", flush=True)
            continue
        skipped.pop(code, None)
        path.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n")

    if not args.dry_run and not args.no_download:
        for path in sorted(ems.MANIFEST.glob("EMSR*.json")):
            rec = json.loads(path.read_text())
            if only and rec["code"] not in only:
                continue
            for _a, p in delivered(rec):
                url = p["downloadPath"]
                dest = args.work / "zips" / rec["code"] / url.rsplit("/", 1)[-1]
                if dest.exists() and zip_ok(dest):
                    continue
                dest.parent.mkdir(parents=True, exist_ok=True)
                try:
                    data = ems.get(url, timeout=600)
                except urllib.error.HTTPError as exc:
                    if exc.code not in REFUSALS:
                        # Never build an activation without a package that
                        # only failed for now: fail, so nothing is published
                        # and the next run tries again.
                        SKIPPED.write_text(json.dumps(dict(sorted(skipped.items())), indent=1) + "\n")
                        raise SystemExit(f"{url}: HTTP {exc.code} after retries; try again later")
                    skipped[url] = {"reason": f"download answered HTTP {exc.code}"}
                    print(f"  skip {url}: HTTP {exc.code}", flush=True)
                    continue
                skipped.pop(url, None)
                tmp = dest.with_suffix(".part")
                tmp.write_bytes(data)
                tmp.rename(dest)
                if not zip_ok(dest):
                    dest.unlink()
                    raise SystemExit(f"{url}: not a valid zip")
                print(f"  {dest.name} {len(data) / 1e6:.1f} MB", flush=True)

    if not args.dry_run:
        SKIPPED.write_text(json.dumps(dict(sorted(skipped.items())), indent=1) + "\n")
    print(json.dumps({"changed": changed}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
