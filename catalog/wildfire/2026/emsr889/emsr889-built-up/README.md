# EMSR889 Wildfire in Pyrenees Regional Park, France: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR889](https://mapping.emergency.copernicus.eu/activations/EMSR889/), Wildfire in Pyrenees Regional Park, France (Wildfire, France; event 2026-07-05, activated 2026-07-07): 124 features from 1 product package(s), AOI 01 Trevillach. Rows by `damage_gra`: Possibly damaged (124). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR889. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR889] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr889-built-up.parquet` (GeoParquet), `emsr889-built-up.pmtiles` (tiles, layer `emsr889-built-up`), `styles/default.json`.

## Columns

33 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (124) |
| `product_type` | `GRA` (124) |
| `notation` | `Building point` (124) |
| `det_method` | `Photo-interpretation` (124) |
| `damage_gra` | `Possibly damaged` (124) |
| `obj_type` | `995-Unclassified` (98), `12-Non-residential Buildings` (23), `11-Residential Buildings` (3) |
| `info` | `997-Not Applicable` (101), `1274-Other buildings not elsewhere classified` (19), `1272-Buildings used as places of worship and for religious activities` (2), `1271-Non-residential farm buildings` (1) |
| `dmg_src_name` | `Legion` (124) |
| `or_src_name` | `Open Street Map` (124) |

## Provenance

From the EMS Rapid Mapping API record of EMSR889 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr889/emsr889-built-up/collection.json).
