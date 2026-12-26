# EMSR770 Flood in Bosnia and Herzegovina: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR770](https://mapping.emergency.copernicus.eu/activations/EMSR770/), Flood in Bosnia and Herzegovina (Flood, Bosnia and Herzegovina): 895 features from 5 product package(s), AOI 01 Konjic, 02 Jablanica, 03 Bakovici. Rows by `damage_gra`: Possibly damaged (548), Damaged (193), Destroyed (154). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR770. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR770] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr770-built-up.parquet` (GeoParquet), `emsr770-built-up.pmtiles` (tiles, layer `emsr770-built-up`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (895) |
| `product_type` | `GRA` (895) |
| `notation` | `Building point` (895) |
| `det_method` | `Photo-interpretation` (681), `Not Applicable` (214) |
| `damage_gra` | `Possibly damaged` (548), `Damaged` (193), `Destroyed` (154) |
| `obj_type` | `11-Residential Buildings` (659), `12-Non-residential Buildings` (236) |
| `info` | `997-Not Applicable` (767), `127-Other non-residential buildings` (128) |
| `dmg_src_name` | `Pleiades-1A-1B` (665), `SPOT-6-7` (230) |
| `or_src_name` | `Pleiades-1A-1B` (239), `WorldView-1` (236), `ESRI World Imagery` (230), `Open Street Map` (181) |

## Provenance

From the EMS Rapid Mapping API record of EMSR770 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR770_AOI01_GRA_PRODUCT_v2.zip`: AOI 01, Grading, first product, version 2
- `EMSR770_AOI02_GRA_MONIT01_v1.zip`: AOI 02, Grading, monitoring 1, version 1
- `EMSR770_AOI02_GRA_MONIT02_v2.zip`: AOI 02, Grading, monitoring 2, version 2
- `EMSR770_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR770_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr770/emsr770-built-up/collection.json).
