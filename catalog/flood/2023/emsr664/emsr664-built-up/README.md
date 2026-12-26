# EMSR664 Flood in Italy: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR664](https://mapping.emergency.copernicus.eu/activations/EMSR664/), Flood in Italy (Flood, Italy): 12,759 features from 8 product package(s), AOI 01 Forlì, 02 Lugo, 03 Castel Bolognese, 04 Faenza, 05 Cesena, 06 Budrio, 07 Ravenna, 08 Montalbano. Rows by `damage_gra`: Possibly damaged (9,414), Damaged (3,343), Destroyed (2). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR664. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR664] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr664-built-up.parquet` (GeoParquet), `emsr664-built-up.pmtiles` (tiles, layer `emsr664-built-up`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (12,759) |
| `product_type` | `GRA` (12,759) |
| `notation` | `Building point` (12,759) |
| `det_method` | `Photo-interpretation` (12,752), `Not Applicable` (7) |
| `damage_gra` | `Possibly damaged` (9,414), `Damaged` (3,343), `Destroyed` (2) |
| `obj_type` | `995-Unclassified` (11,307), `12-Non-residential Buildings` (1,279), `11-Residential Buildings` (173) |
| `info` | `997-Not Applicable` (11,483), `1251-Industrial buildings` (718), `1252-Reservoirs, silos and warehouses` (328), `1271-Non-residential farm buildings` (110) |
| `dmg_src_name` | `SPOT-6-7` (7,218), `Pleiades-1A-1B` (5,178), `WorldView-2` (315), `Drone Imagery` (42) |
| `or_src_name` | `Open Street Map` (12,659), `WorldView-2` (35), `SPOT-6-7` (31), `Pleiades-1A-1B` (19) |

## Provenance

From the EMS Rapid Mapping API record of EMSR664 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR664_AOI01_GRA_PRODUCT_v2.zip`: AOI 01, Grading, first product, version 2
- `EMSR664_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR664_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR664_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR664_AOI05_GRA_PRODUCT_v2.zip`: AOI 05, Grading, first product, version 2
- `EMSR664_AOI06_GRA_PRODUCT_v1.zip`: AOI 06, Grading, first product, version 1
- `EMSR664_AOI07_GRA_PRODUCT_v2.zip`: AOI 07, Grading, first product, version 2
- `EMSR664_AOI08_GRA_PRODUCT_v1.zip`: AOI 08, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr664/emsr664-built-up/collection.json).
