# EMSR867 Tropical Cyclone GEZANI-26 in Madagascar: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR867](https://mapping.emergency.copernicus.eu/activations/EMSR867/), Tropical Cyclone GEZANI-26 in Madagascar (Storm, Madagascar): 44,019 features from 9 product package(s), AOI 01 Toamasina, 02 Mahavelona, 03 Ambatondrazaka, 04 Antananarivo, 07 Toamasina North West, 08 Toamasina South West. Rows by `damage_gra`: Possibly damaged (17,717), Damaged (14,326), Destroyed (11,976). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR867. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR867] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr867-built-up.parquet` (GeoParquet), `emsr867-built-up.pmtiles` (tiles, layer `emsr867-built-up`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (44,019) |
| `product_type` | `GRA` (44,019) |
| `notation` | `Building point` (44,019) |
| `det_method` | `Photo-interpretation` (44,014), `Not Applicable` (5) |
| `damage_gra` | `Possibly damaged` (17,717), `Damaged` (14,326), `Destroyed` (11,976) |
| `obj_type` | `11-Residential Buildings` (40,656), `12-Non-residential Buildings` (3,363) |
| `info` | `997-Not Applicable` (40,656), `127-Other non-residential buildings` (2,450), `125-Industrial buildings and warehouses` (661), `1263-School, university and research buildings` (62) |
| `dmg_src_name` | `Legion` (37,272), `Pleiades-1A-1B` (6,664), `WorldView-3` (83) |
| `or_src_name` | `Pleiades Neo` (35,702), `ESRI World Imagery` (8,219), `Open Street Map` (98) |

## Provenance

From the EMS Rapid Mapping API record of EMSR867 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR867_AOI01_GRA_MONIT01_v1.zip`: AOI 01, Grading, monitoring 1, version 1
- `EMSR867_AOI01_GRA_PRODUCT_v3.zip`: AOI 01, Grading, first product, version 3
- `EMSR867_AOI02_GRA_PRODUCT_v2.zip`: AOI 02, Grading, first product, version 2
- `EMSR867_AOI03_GRA_MONIT01_v1.zip`: AOI 03, Grading, monitoring 1, version 1
- `EMSR867_AOI03_GRA_PRODUCT_v2.zip`: AOI 03, Grading, first product, version 2
- `EMSR867_AOI04_GRA_PRODUCT_v2.zip`: AOI 04, Grading, first product, version 2
- `EMSR867_AOI07_GRA_PRODUCT_v1.zip`: AOI 07, Grading, first product, version 1
- `EMSR867_AOI08_GRA_MONIT01_v1.zip`: AOI 08, Grading, monitoring 1, version 1
- `EMSR867_AOI08_GRA_PRODUCT_v1.zip`: AOI 08, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2026/emsr867/emsr867-built-up/collection.json).
