# EMSR773 Flood in Valencia Region, Spain: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR773](https://mapping.emergency.copernicus.eu/activations/EMSR773/), Flood in Valencia Region, Spain (Flood, Spain): 8,195 features from 24 product package(s), AOI 03 Horta Sud, 05 Letur, 10 Cheste, 12 Godelleta, 13 Monserrat, 14 Alcudia, 15 Alhaurin de la Torre, 16 Benicull de Xuquer, 17 Alzira, 18 Alginet, 19 Llombai, 20 Montroi, 21 Turis, 26 Siete Aguas, 27 Requena, 28 Pedralba, 29 El Mas del Moro, 30 Valencia Sud, 31 Cases Del Riu, 33 Sot de Chera, 34 Camporrobles, 35 Alcasser, 36 Paterna. Rows by `damage_gra`: Damaged (4,968), Possibly damaged (3,011), Destroyed (216). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR773. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR773] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr773-built-up.parquet` (GeoParquet), `emsr773-built-up.pmtiles` (tiles, layer `emsr773-built-up`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (8,195) |
| `product_type` | `GRA` (8,195) |
| `notation` | `Building point` (8,195) |
| `det_method` | `Photo-interpretation` (8,185), `Not Applicable` (10) |
| `damage_gra` | `Damaged` (4,968), `Possibly damaged` (3,011), `Destroyed` (216) |
| `obj_type` | `12-Non-residential Buildings` (4,037), `11-Residential Buildings` (2,578), `995-Unclassified` (1,580) |
| `info` | `997-Not Applicable` (6,614), `1251-Industrial buildings` (870), `127-Other non-residential buildings` (290), `1271-Non-residential farm buildings` (143) |
| `dmg_src_name` | `GeoEye-1` (4,036), `Plane Imagery` (2,673), `Pleiades-1A-1B` (1,373), `Drone Imagery` (113) |
| `or_src_name` | `Open Street Map` (4,400), `GeoEye-1` (2,220), `ESRI World Imagery` (769), `WorldView-2` (328) |

## Provenance

From the EMS Rapid Mapping API record of EMSR773 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR773_AOI03_GRA_PRODUCT_v2.zip`: AOI 03, Grading, first product, version 2
- `EMSR773_AOI05_GRA_PRODUCT_v1.zip`: AOI 05, Grading, first product, version 1
- `EMSR773_AOI10_GRA_PRODUCT_v1.zip`: AOI 10, Grading, first product, version 1
- `EMSR773_AOI12_GRA_PRODUCT_v1.zip`: AOI 12, Grading, first product, version 1
- `EMSR773_AOI13_GRA_PRODUCT_v1.zip`: AOI 13, Grading, first product, version 1
- `EMSR773_AOI14_GRA_MONIT01_v1.zip`: AOI 14, Grading, monitoring 1, version 1
- `EMSR773_AOI14_GRA_PRODUCT_v1.zip`: AOI 14, Grading, first product, version 1
- `EMSR773_AOI15_GRA_PRODUCT_v1.zip`: AOI 15, Grading, first product, version 1
- `EMSR773_AOI16_GRA_PRODUCT_v1.zip`: AOI 16, Grading, first product, version 1
- `EMSR773_AOI17_GRA_PRODUCT_v2.zip`: AOI 17, Grading, first product, version 2
- `EMSR773_AOI18_GRA_PRODUCT_v1.zip`: AOI 18, Grading, first product, version 1
- `EMSR773_AOI19_GRA_PRODUCT_v1.zip`: AOI 19, Grading, first product, version 1
- `EMSR773_AOI20_GRA_PRODUCT_v1.zip`: AOI 20, Grading, first product, version 1
- `EMSR773_AOI21_GRA_PRODUCT_v1.zip`: AOI 21, Grading, first product, version 1
- `EMSR773_AOI26_GRA_PRODUCT_v1.zip`: AOI 26, Grading, first product, version 1
- `EMSR773_AOI27_GRA_PRODUCT_v1.zip`: AOI 27, Grading, first product, version 1
- `EMSR773_AOI28_GRA_PRODUCT_v1.zip`: AOI 28, Grading, first product, version 1
- `EMSR773_AOI29_GRA_PRODUCT_v1.zip`: AOI 29, Grading, first product, version 1
- `EMSR773_AOI30_GRA_PRODUCT_v1.zip`: AOI 30, Grading, first product, version 1
- `EMSR773_AOI31_GRA_PRODUCT_v1.zip`: AOI 31, Grading, first product, version 1
- `EMSR773_AOI33_GRA_PRODUCT_v1.zip`: AOI 33, Grading, first product, version 1
- `EMSR773_AOI34_GRA_PRODUCT_v1.zip`: AOI 34, Grading, first product, version 1
- `EMSR773_AOI35_GRA_PRODUCT_v1.zip`: AOI 35, Grading, first product, version 1
- `EMSR773_AOI36_GRA_PRODUCT_v2.zip`: AOI 36, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr773/emsr773-built-up/collection.json).
