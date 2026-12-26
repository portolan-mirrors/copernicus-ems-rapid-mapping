# EMSR939 Flood in Manabi, Ecuador: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR939](https://mapping.emergency.copernicus.eu/activations/EMSR939/), Flood in Manabi, Ecuador (Flood, Ecuador): 377 features from 2 product package(s), AOI 01 San Vicente. Rows by `damage_gra`: Possibly damaged (230), Damaged (99), Destroyed (48). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR939. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR939] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr939-built-up.parquet` (GeoParquet), `emsr939-built-up.pmtiles` (tiles, layer `emsr939-built-up`), `styles/default.json`.

## Columns

33 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (377) |
| `product_type` | `GRA` (377) |
| `notation` | `Building point` (377) |
| `det_method` | `Photo-interpretation` (377) |
| `damage_gra` | `Possibly damaged` (230), `Damaged` (99), `Destroyed` (48) |
| `obj_type` | `995-Unclassified` (254), `11-Residential Buildings` (96), `12-Non-residential Buildings` (27) |
| `info` | `997-Not Applicable` (350), `127-Other non-residential buildings` (27) |
| `dmg_src_name` | `Pleiades Neo` (220), `WorldView-3` (157) |
| `or_src_name` | `Open Street Map` (278), `Pleiades-1A-1B` (97), `Pleiades Neo` (2) |

## Provenance

From the EMS Rapid Mapping API record of EMSR939 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR939_AOI01_GRA_MONIT01_v1.zip`: AOI 01, Grading, monitoring 1, version 1
- `EMSR939_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr939/emsr939-built-up/collection.json).
