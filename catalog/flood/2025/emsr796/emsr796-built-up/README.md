# EMSR796 Flood In Ecuador: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR796](https://mapping.emergency.copernicus.eu/activations/EMSR796/), Flood In Ecuador (Flood, Ecuador): 658 features from 12 product package(s), AOI 01 Celica, 02 Portovelo, 03 San Roque, 04 Chaguarpamba, 05 Balsas, 07 Olmedo. Rows by `damage_gra`: Possibly damaged (609), Damaged (32), Destroyed (17). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR796. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR796] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr796-built-up.parquet` (GeoParquet), `emsr796-built-up.pmtiles` (tiles, layer `emsr796-built-up`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (658) |
| `product_type` | `GRA` (658) |
| `notation` | `Building point` (658) |
| `det_method` | `Photo-interpretation` (557), `Not Applicable` (101) |
| `damage_gra` | `Possibly damaged` (609), `Damaged` (32), `Destroyed` (17) |
| `obj_type` | `11-Residential Buildings` (445), `12-Non-residential Buildings` (213) |
| `info` | `997-Not Applicable` (446), `1251-Industrial buildings` (121), `127-Other non-residential buildings` (76), `1274-Other buildings not elsewhere classified` (10) |
| `dmg_src_name` | `Pleiades Neo` (636), `WorldView-3` (12), `Pleiades-1A-1B` (10) |
| `or_src_name` | `Pleiades Neo` (418), `Pleiades-1A-1B` (132), `Open Street Map` (107), `GeoEye-1` (1) |

## Provenance

From the EMS Rapid Mapping API record of EMSR796 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR796_AOI01_GRA_MONIT01_v1.zip`: AOI 01, Grading, monitoring 1, version 1
- `EMSR796_AOI01_GRA_MONIT02_v1.zip`: AOI 01, Grading, monitoring 2, version 1
- `EMSR796_AOI01_GRA_PRODUCT_v2.zip`: AOI 01, Grading, first product, version 2
- `EMSR796_AOI02_GRA_MONIT01_v1.zip`: AOI 02, Grading, monitoring 1, version 1
- `EMSR796_AOI02_GRA_MONIT02_v1.zip`: AOI 02, Grading, monitoring 2, version 1
- `EMSR796_AOI03_GRA_MONIT01_v2.zip`: AOI 03, Grading, monitoring 1, version 2
- `EMSR796_AOI03_GRA_MONIT02_v1.zip`: AOI 03, Grading, monitoring 2, version 1
- `EMSR796_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR796_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR796_AOI05_GRA_PRODUCT_v1.zip`: AOI 05, Grading, first product, version 1
- `EMSR796_AOI07_GRA_MONIT01_v1.zip`: AOI 07, Grading, monitoring 1, version 1
- `EMSR796_AOI07_GRA_PRODUCT_v2.zip`: AOI 07, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr796/emsr796-built-up/collection.json).
