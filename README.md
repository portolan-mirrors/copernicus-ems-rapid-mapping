# Copernicus EMS Rapid Mapping products (Portolan mirror)

This repository builds and maintains a [Portolan](https://www.portolan-sdi.org/)
mirror of the vector products of the public
[Copernicus Emergency Management Service (EMS) Rapid Mapping](https://mapping.emergency.copernicus.eu/activations/)
activations. On request of an authorised user, EMS maps floods, fires,
earthquakes, storms and other disasters from satellite and aerial imagery:
the extent of the event, and the damage to buildings, roads and facilities.

- Published catalog: <https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/catalog.json>
- Hosting page: <https://source.coop/portolan-mirrors/copernicus-ems-rapid-mapping>
- Data browser: <https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/catalog.json>
- Request: [portolan-sdi/portolan-data#145](https://github.com/portolan-sdi/portolan-data/issues/145)
- Contact: nissim@radiant.earth

The repository holds the STAC metadata, the API manifest and the build
scripts. The data files are in the bucket only.

## What is mirrored

Every activation that the public EMS API lists
(`public-activations-info`), from EMSR656 (March 2023) on. For each delivered
product (first estimate, delineation, grading, and their monitoring
products) the vector layers of its package are converted to GeoParquet.
Map PDFs, the imagery COGs (third-party satellite imagery) and the summary
spreadsheets are not mirrored.

Not mirrored, and why:

- **Activations before EMSR656.** The API answers "Authentication
  credentials were not provided." for them. This mirror does not log in.
- **Restricted products.** The API marks an activation `sensitive`, and EMS
  can restrict a product "for security reasons or for the protection of
  third party rights" (citation guidelines). `tools/fetch.py` skips both and
  lists them in `manifest/skipped.json`, with every package the backend
  refused.

## Layout

```text
catalog/<category>/[<year>/]<code>/<code>-<family>/
    collection.json  README.md  AGENTS.md  styles/default.json
    <code>-<family>.parquet  <code>-<family>.pmtiles  thumbnail.png   (bucket only)
catalog/combined/{observed-events,built-up-damage,areas-of-interest}/
```

- One subcatalog per activation, under its hazard category. Flood, Wildfire
  and Storm have a year level (the year of activation).
- One collection per layer family. A family merges the EMS layers of one
  kind over every AOI and product of the activation, for example
  `observedEventA`, `observedEventL` and `observedEventP` in
  `observed-event`. The `aoi_number`, `product`, `monitoring_number`,
  `source_layer` and `source_file` columns name the origin of each row.
- The combined collections hold every activation in one file, with the
  activation's category, countries, name and times on each row.

## The pipeline

| Step | Script | What it does |
|---|---|---|
| 1 | `tools/fetch.py` | Lists the activations, reads each one's API record into `manifest/activations/`, downloads the product packages (one request a second) |
| 2 | `tools/stage.py` | Reads the GeoPackage (or, before late 2023, the shapefiles) of each package, merges each family, writes GeoParquet and `manifest/collections/` |
| 3 | `tools/combine.py` | Writes the combined collections |
| 4 | `tools/tile.py` | PMTiles with tippecanoe |
| 5 | `tools/sld_palette.py` | Reads the EMS colours from the SLD files in the packages |
| 6 | `tools/make_catalog.py` | Writes the STAC JSON, styles, READMEs and per-collection agent guides |
| 7 | `tools/thumbnail.py` | 3:2 thumbnails with chiitiler, on the Esri light grey canvas |
| 8 | `tests/run_all.py` | The gates |

See [AGENTS.md](AGENTS.md) for the rebuild commands.

## How this mirror stays current

`.github/workflows/sync.yml` runs every day at 05:23 UTC with no person or
agent in the loop:

1. It lists the public activations (three API pages) and compares each
   activation's `lastUpdate` with its record in `manifest/activations/`.
   Most days nothing moved and the run stops there.
2. A new or changed activation is read again. If its set of delivered
   packages (download path and version id) is the same, only its metadata
   is regenerated. Otherwise the new packages are downloaded at one request a
   second, and only that activation's collections are rebuilt.
3. The GeoParquet that the bucket serves for each rebuilt collection is
   checked against its `file:checksum` and archived under
   `<collection>/versions/<date>.parquet` (an `archive` asset, never
   overwritten). The combined collections are updated by replacing the rows
   of the rebuilt activations.
4. The gates run, then archives, data and metadata upload in that order with
   the portolan-mirrors org OIDC role (no stored secret), and a separate job
   commits `catalog/` and `manifest/` to `main`.

A failed run opens (or comments on) one "Sync failed" issue. Run the
workflow by hand with `only` and `force` to rebuild given activations, or
with `dry_run` to see what is due.

Every Monday `.github/workflows/docs-check.yml` runs, against the published
data, every hand-written query and claim check and the queries of a fixed
sample of 12 generated collection guides (`tests/test_queries.py`). A
failure shows only as a failed run of that workflow; it opens no issue.

## License and credit

The data: Copernicus EMS citation guidelines, quoted:

> Under Copernicus and Commission Delegated Regulations [ Regulation (EU) No
> 377/2014 and Commission Delegated Regulation (EU) No 1159/2013 ] the
> information produced by the Copernicus Emergency Management Service shall
> be made available to the public on a full, open and free-of-charge basis.

Every copy must name the source: "Copernicus Emergency Management Service
(© European Union, 2012-present_year)", or for one activation, for example,
"Copernicus Emergency Management Service (© 2025 European Union), EMSR780"
([citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/)).
Many reference features (roads, buildings) come from OpenStreetMap, as their
`or_src_name` column (`Open Street Map`) says. OpenStreetMap data is under the
[ODbL](https://www.openstreetmap.org/copyright), which asks for the credit
"© OpenStreetMap contributors".

The code in this repository is under the license in [LICENSE](LICENSE).
