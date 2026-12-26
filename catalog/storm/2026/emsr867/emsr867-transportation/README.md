# EMSR867 Tropical Cyclone GEZANI-26 in Madagascar: transportation

The transportation layers (`transportationL`, `transportationA`) of the Copernicus EMS Rapid Mapping activation [EMSR867](https://mapping.emergency.copernicus.eu/activations/EMSR867/), Tropical Cyclone GEZANI-26 in Madagascar (Storm, Madagascar): 5,623 features from 9 product package(s), AOI 01 Toamasina, 02 Mahavelona, 03 Ambatondrazaka, 04 Antananarivo, 07 Toamasina North West, 08 Toamasina South West. Rows by `damage_gra`: No visible damage (5,166), Not Analysed (282), Possibly damaged (158), and 2 more values (17 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR867. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR867] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr867-transportation.parquet` (GeoParquet), `emsr867-transportation.pmtiles` (tiles, layer `emsr867-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (5,616), `transportationA` (7) |
| `product_type` | `GRA` (5,623) |
| `notation` | `Not Applicable` (5,623) |
| `det_method` | `Photo-interpretation` (5,507), `Not Applicable` (116) |
| `damage_gra` | `No visible damage` (5,166), `Not Analysed` (282), `Possibly damaged` (158), `Destroyed` (10) |
| `obj_type` | `211-Highways, Streets and Roads` (5,399), `212-Railways` (206), `213-Airfield` (18) |
| `info` | `21122-Local Road` (3,757), `21124-Cart Track` (980), `21120-Primary Road` (364), `21121-Secondary Road` (292) |
| `dmg_src_name` | `Pleiades-1A-1B` (3,128), `Legion` (2,131), `WorldView-3` (302), `Not Applicable` (62) |
| `or_src_name` | `Open Street Map` (5,606), `ESRI World Imagery` (17) |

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

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2026/emsr867/emsr867-transportation/collection.json).
