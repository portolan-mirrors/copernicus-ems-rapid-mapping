# EMSR680 Flood in Slovenia: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR680](https://mapping.emergency.copernicus.eu/activations/EMSR680/), Flood in Slovenia (Flood, Slovenia): 884 features from 8 product package(s), AOI 05 Solcava, 06 Luce, 07 Ljubno, 09 Gornji Grad, 12 Krapje, 13 Dolnja Bistrica, 14 Podvolovljek, 15 Prevalje. Rows by `damage_gra`: Possibly damaged (646), Damaged (183), Destroyed (55). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR680. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR680] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr680-built-up.parquet` (GeoParquet), `emsr680-built-up.pmtiles` (tiles, layer `emsr680-built-up`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (884) |
| `product_type` | `GRA` (884) |
| `notation` | `Building point` (884) |
| `det_method` | `Photo-interpretation` (873), `Not Applicable` (11) |
| `damage_gra` | `Possibly damaged` (646), `Damaged` (183), `Destroyed` (55) |
| `obj_type` | `11-Residential Buildings` (780), `12-Non-residential Buildings` (94), `995-Unclassified` (10) |
| `info` | `997-Not Applicable` (793), `127-Other non-residential buildings` (41), `1274-Other buildings not elsewhere classified` (18), `1271-Non-residential farm buildings` (15) |
| `dmg_src_name` | `Pleiades-1A-1B` (461), `Aerial Imagery` (407), `WorldView-2` (9), `GeoEye-1` (6) |
| `or_src_name` | `SPOT-6-7` (329), `Open Street Map` (270), `GeoEye-1` (238), `ESRI World Imagery` (33) |

## Provenance

From the EMS Rapid Mapping API record of EMSR680 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR680_AOI05_GRA_PRODUCT_v1.zip`: AOI 05, Grading, first product, version 1
- `EMSR680_AOI06_GRA_PRODUCT_v1.zip`: AOI 06, Grading, first product, version 1
- `EMSR680_AOI07_GRA_PRODUCT_v1.zip`: AOI 07, Grading, first product, version 1
- `EMSR680_AOI09_GRA_PRODUCT_v2.zip`: AOI 09, Grading, first product, version 2
- `EMSR680_AOI12_GRA_PRODUCT_v1.zip`: AOI 12, Grading, first product, version 1
- `EMSR680_AOI13_GRA_PRODUCT_v1.zip`: AOI 13, Grading, first product, version 1
- `EMSR680_AOI14_GRA_PRODUCT_v2.zip`: AOI 14, Grading, first product, version 2
- `EMSR680_AOI15_GRA_PRODUCT_v2.zip`: AOI 15, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr680/emsr680-built-up/collection.json).
