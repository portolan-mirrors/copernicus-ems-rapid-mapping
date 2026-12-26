# EMSR927 Flood in Nepal: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR927](https://mapping.emergency.copernicus.eu/activations/EMSR927/), Flood in Nepal (Flood, Nepal): 7,637 features from 6 product package(s), AOI 01 Syapru Besi, 02 Timure, 03 Bidur, 05 Phosretar. Rows by `damage_gra`: Destroyed (5,689), Possibly damaged (1,232), Damaged (716). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR927. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR927] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr927-built-up.parquet` (GeoParquet), `emsr927-built-up.pmtiles` (tiles, layer `emsr927-built-up`), `styles/default.json`.

## Columns

33 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (7,637) |
| `product_type` | `GRA` (7,637) |
| `notation` | `Building point` (7,637) |
| `det_method` | `Photo-interpretation` (7,634), `Not Applicable` (3) |
| `damage_gra` | `Destroyed` (5,689), `Possibly damaged` (1,232), `Damaged` (716) |
| `obj_type` | `11-Residential Buildings` (6,088), `995-Unclassified` (969), `12-Non-residential Buildings` (580) |
| `info` | `997-Not Applicable` (7,057), `127-Other non-residential buildings` (471), `1224-Correctional` (58), `125-Industrial buildings and warehouses` (16) |
| `dmg_src_name` | `RESURSP` (2,533), `ALOS` (2,343), `Legion` (979), `Pleiades Neo` (596) |
| `or_src_name` | `Overture` (5,005), `Open Street Map` (1,323), `Pleiades Neo` (652), `ESRI World Imagery` (454) |

## Provenance

From the EMS Rapid Mapping API record of EMSR927 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR927_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR927_AOI02_GRA_PRODUCT_v2.zip`: AOI 02, Grading, first product, version 2
- `EMSR927_AOI03_GRA_MONIT01_v1.zip`: AOI 03, Grading, monitoring 1, version 1
- `EMSR927_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR927_AOI05_GRA_MONIT01_v2.zip`: AOI 05, Grading, monitoring 1, version 2
- `EMSR927_AOI05_GRA_PRODUCT_v3.zip`: AOI 05, Grading, first product, version 3

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr927/emsr927-built-up/collection.json).
