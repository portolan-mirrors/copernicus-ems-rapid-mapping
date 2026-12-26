# EMSR837 Wildfires in West Spain: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR837](https://mapping.emergency.copernicus.eu/activations/EMSR837/), Wildfires in West Spain (Wildfire, Spain): 72,213 features from 20 product package(s), AOI 01 Ourense Province, 02 Odollo, 03 Portilla de la Reina, 04 Villablino, 05 Jimenez de Jamuz, 06 Ferreruela, 07 Plasencia, 08 Llerena, 09 Paradina, 10 San Bartolome de Pinares, 11 El Herradon, 12 A Gudina, 13 Verin, 14 Monforte De Lemos, 15 Garano, 16 Canalejas, 17 San Cristobal de los Mochuelos. Rows by `damage_gra`: No visible damage (60,256), Not Analysed (11,751), Possibly damaged (206). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR837. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR837] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr837-transportation.parquet` (GeoParquet), `emsr837-transportation.pmtiles` (tiles, layer `emsr837-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (72,213) |
| `product_type` | `GRA` (72,213) |
| `notation` | `Not Applicable` (72,213) |
| `det_method` | `Photo-interpretation` (63,576), `Not Applicable` (8,637) |
| `damage_gra` | `No visible damage` (60,256), `Not Analysed` (11,751), `Possibly damaged` (206) |
| `obj_type` | `211-Highways, Streets and Roads` (71,898), `212-Railways` (315) |
| `info` | `21124-Cart Track` (34,754), `21122-Local Road` (31,627), `2111-Highways` (2,128), `21120-Primary Road` (1,845) |
| `dmg_src_name` | `SPOT-6-7` (26,577), `GeoEye-1` (17,366), `Legion` (13,512), `WorldView-2` (6,632) |
| `or_src_name` | `Open Street Map` (72,195), `Sentinel-2` (10), `SPOT-6-7` (8) |

## Provenance

From the EMS Rapid Mapping API record of EMSR837 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR837_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR837_AOI02_GRA_MONIT01_v2.zip`: AOI 02, Grading, monitoring 1, version 2
- `EMSR837_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR837_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR837_AOI04_GRA_MONIT01_v1.zip`: AOI 04, Grading, monitoring 1, version 1
- `EMSR837_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR837_AOI05_GRA_PRODUCT_v3.zip`: AOI 05, Grading, first product, version 3
- `EMSR837_AOI06_GRA_PRODUCT_v3.zip`: AOI 06, Grading, first product, version 3
- `EMSR837_AOI07_GRA_PRODUCT_v1.zip`: AOI 07, Grading, first product, version 1
- `EMSR837_AOI08_GRA_PRODUCT_v1.zip`: AOI 08, Grading, first product, version 1
- `EMSR837_AOI09_GRA_PRODUCT_v1.zip`: AOI 09, Grading, first product, version 1
- `EMSR837_AOI10_GRA_PRODUCT_v1.zip`: AOI 10, Grading, first product, version 1
- `EMSR837_AOI11_GRA_PRODUCT_v1.zip`: AOI 11, Grading, first product, version 1
- `EMSR837_AOI12_GRA_PRODUCT_v1.zip`: AOI 12, Grading, first product, version 1
- `EMSR837_AOI13_GRA_MONIT01_v1.zip`: AOI 13, Grading, monitoring 1, version 1
- `EMSR837_AOI13_GRA_PRODUCT_v2.zip`: AOI 13, Grading, first product, version 2
- `EMSR837_AOI14_GRA_PRODUCT_v1.zip`: AOI 14, Grading, first product, version 1
- `EMSR837_AOI15_GRA_PRODUCT_v1.zip`: AOI 15, Grading, first product, version 1
- `EMSR837_AOI16_GRA_PRODUCT_v2.zip`: AOI 16, Grading, first product, version 2
- `EMSR837_AOI17_GRA_PRODUCT_v1.zip`: AOI 17, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr837/emsr837-transportation/collection.json).
