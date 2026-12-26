# EMSR921 Wildfire in Aragon, Spain: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR921](https://mapping.emergency.copernicus.eu/activations/EMSR921/), Wildfire in Aragon, Spain (Wildfire, Spain; event 2026-08-10, activated 2026-08-15): 37 features from 1 product package(s), AOI 01 Santa Cruz del la Seros. Rows by `damage_gra`: Possibly damaged (30), Damaged (7). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR921. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR921] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr921-built-up.parquet` (GeoParquet), `emsr921-built-up.pmtiles` (tiles, layer `emsr921-built-up`), `styles/default.json`.

## Columns

33 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (37) |
| `product_type` | `GRA` (37) |
| `notation` | `Building point` (37) |
| `det_method` | `Photo-interpretation` (37) |
| `damage_gra` | `Possibly damaged` (30), `Damaged` (7) |
| `obj_type` | `12-Non-residential Buildings` (28), `995-Unclassified` (8), `11-Residential Buildings` (1) |
| `info` | `127-Other non-residential buildings` (26), `997-Not Applicable` (9), `1272-Buildings used as places of worship and for religious activities` (2) |
| `dmg_src_name` | `SPOT-6-7` (37) |
| `or_src_name` | `SPOT-6-7` (26), `Open Street Map` (11) |

## Provenance

From the EMS Rapid Mapping API record of EMSR921 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr921/emsr921-built-up/collection.json).
