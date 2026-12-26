# EMSR900 Wildfire in Central Spain: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR900](https://mapping.emergency.copernicus.eu/activations/EMSR900/), Wildfire in Central Spain (Wildfire, Spain): 4,784 features from 8 product package(s), AOI 01 Brieva, 02 Villa del Prado, 04 Piedralaves, 05 San Martin de Valdeiglesias, 06 Navas del Rey, 07 La Rinconada. Rows by `damage_gra`: Possibly damaged (3,763), Damaged (661), Destroyed (360). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR900. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR900] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr900-built-up.parquet` (GeoParquet), `emsr900-built-up.pmtiles` (tiles, layer `emsr900-built-up`), `styles/default.json`.

## Columns

33 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (4,784) |
| `product_type` | `GRA` (4,784) |
| `notation` | `Building point` (4,784) |
| `det_method` | `Photo-interpretation` (4,165), `Not Applicable` (619) |
| `damage_gra` | `Possibly damaged` (3,763), `Damaged` (661), `Destroyed` (360) |
| `obj_type` | `11-Residential Buildings` (2,851), `995-Unclassified` (1,723), `12-Non-residential Buildings` (210) |
| `info` | `997-Not Applicable` (4,574), `1274-Other buildings not elsewhere classified` (92), `127-Other non-residential buildings` (89), `1271-Non-residential farm buildings` (15) |
| `dmg_src_name` | `Legion` (4,180), `Pleiades-1A-1B` (604) |
| `or_src_name` | `Overture` (3,632), `Legion` (666), `SPOT-6-7` (389), `Pleiades-1A-1B` (76) |

## Provenance

From the EMS Rapid Mapping API record of EMSR900 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR900_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR900_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR900_AOI04_GRA_MONIT01_v1.zip`: AOI 04, Grading, monitoring 1, version 1
- `EMSR900_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR900_AOI05_GRA_MONIT01_v1.zip`: AOI 05, Grading, monitoring 1, version 1
- `EMSR900_AOI05_GRA_PRODUCT_v1.zip`: AOI 05, Grading, first product, version 1
- `EMSR900_AOI06_GRA_PRODUCT_v1.zip`: AOI 06, Grading, first product, version 1
- `EMSR900_AOI07_GRA_PRODUCT_v1.zip`: AOI 07, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr900/emsr900-built-up/collection.json).
