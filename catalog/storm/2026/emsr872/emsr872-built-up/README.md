# EMSR872 Tropical Cyclone Sinlaku in Micronesia: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR872](https://mapping.emergency.copernicus.eu/activations/EMSR872/), Tropical Cyclone Sinlaku in Micronesia (Storm, Micronesia): 1,417 features from 11 product package(s), AOI 01 Parem, 02 Udot, 03 Uman, 04 Nukaf, 05 Fana Panges, 06 Romonum, 07 Weno, 08 Tonowas, 09 Fefan, 15 Ruo. Rows by `damage_gra`: Possibly damaged (902), Damaged (347), Destroyed (168). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR872. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR872] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr872-built-up.parquet` (GeoParquet), `emsr872-built-up.pmtiles` (tiles, layer `emsr872-built-up`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (1,417) |
| `product_type` | `GRA` (1,417) |
| `notation` | `Building point` (1,417) |
| `det_method` | `Photo-interpretation` (1,407), `Not Applicable` (10) |
| `damage_gra` | `Possibly damaged` (902), `Damaged` (347), `Destroyed` (168) |
| `obj_type` | `11-Residential Buildings` (893), `995-Unclassified` (454), `12-Non-residential Buildings` (70) |
| `info` | `997-Not Applicable` (1,347), `127-Other non-residential buildings` (61), `1274-Other buildings not elsewhere classified` (8), `123-Wholesale and retail trade buildings` (1) |
| `dmg_src_name` | `WorldView-3` (649), `WorldView-2` (568), `Legion` (200) |
| `or_src_name` | `Open Street Map` (1,282), `WorldView-2` (62), `Legion` (59), `WorldView-3` (13) |

## Provenance

From the EMS Rapid Mapping API record of EMSR872 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR872_AOI01_GRA_PRODUCT_v2.zip`: AOI 01, Grading, first product, version 2
- `EMSR872_AOI02_GRA_MONIT01_v1.zip`: AOI 02, Grading, monitoring 1, version 1
- `EMSR872_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR872_AOI03_GRA_PRODUCT_v2.zip`: AOI 03, Grading, first product, version 2
- `EMSR872_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR872_AOI05_GRA_PRODUCT_v1.zip`: AOI 05, Grading, first product, version 1
- `EMSR872_AOI06_GRA_PRODUCT_v2.zip`: AOI 06, Grading, first product, version 2
- `EMSR872_AOI07_GRA_PRODUCT_v2.zip`: AOI 07, Grading, first product, version 2
- `EMSR872_AOI08_GRA_PRODUCT_v3.zip`: AOI 08, Grading, first product, version 3
- `EMSR872_AOI09_GRA_PRODUCT_v3.zip`: AOI 09, Grading, first product, version 3
- `EMSR872_AOI15_GRA_PRODUCT_v1.zip`: AOI 15, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2026/emsr872/emsr872-built-up/collection.json).
