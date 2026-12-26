# EMSR837 Wildfires in West Spain: facilities

The facilities layers (`facilitiesL`, `facilitiesP`, `facilitiesA`) of the Copernicus EMS Rapid Mapping activation [EMSR837](https://mapping.emergency.copernicus.eu/activations/EMSR837/), Wildfires in West Spain (Wildfire, Spain): 303 features from 17 product package(s), AOI 01 Ourense Province, 02 Odollo, 04 Villablino, 05 Jimenez de Jamuz, 06 Ferreruela, 07 Plasencia, 08 Llerena, 10 San Bartolome de Pinares, 11 El Herradon, 12 A Gudina, 13 Verin, 14 Monforte De Lemos, 16 Canalejas, 17 San Cristobal de los Mochuelos. Rows by `damage_gra`: Possibly damaged (300), Damaged (3). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR837. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR837] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr837-facilities.parquet` (GeoParquet), `emsr837-facilities.pmtiles` (tiles, layer `emsr837-facilities`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `facilitiesL` (155), `facilitiesP` (81), `facilitiesA` (67) |
| `product_type` | `GRA` (303) |
| `notation` | `Not Applicable` (303) |
| `det_method` | `Photo-interpretation` (263), `Not Applicable` (22), `Semi-automatic extraction` (18) |
| `damage_gra` | `Possibly damaged` (300), `Damaged` (3) |
| `obj_type` | `22-Pipelines, Communication and Electricity Lines` (148), `23-Complex Constructions on Industrial Sites` (118), `215-Harbours, waterways, dams and other waterworks` (20), `24-Other Civil Engineering Works` (17) |
| `info` | `2224-Local electricity and telecommunication cables` (78), `2302-Power plant constructions` (66), `2214-Long-distance electricity lines` (58), `2301-Constructions for mining or extraction` (36) |
| `dmg_src_name` | `WorldView-2` (105), `GeoEye-1` (96), `SPOT-6-7` (42), `Legion` (29) |
| `or_src_name` | `Open Street Map` (220), `WorldView-2` (64), `ESRI World Imagery` (15), `SPOT-6-7` (4) |

## Provenance

From the EMS Rapid Mapping API record of EMSR837 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR837_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR837_AOI02_GRA_MONIT01_v2.zip`: AOI 02, Grading, monitoring 1, version 2
- `EMSR837_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR837_AOI04_GRA_MONIT01_v1.zip`: AOI 04, Grading, monitoring 1, version 1
- `EMSR837_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR837_AOI05_GRA_PRODUCT_v3.zip`: AOI 05, Grading, first product, version 3
- `EMSR837_AOI06_GRA_PRODUCT_v3.zip`: AOI 06, Grading, first product, version 3
- `EMSR837_AOI07_GRA_PRODUCT_v1.zip`: AOI 07, Grading, first product, version 1
- `EMSR837_AOI08_GRA_PRODUCT_v1.zip`: AOI 08, Grading, first product, version 1
- `EMSR837_AOI10_GRA_PRODUCT_v1.zip`: AOI 10, Grading, first product, version 1
- `EMSR837_AOI11_GRA_PRODUCT_v1.zip`: AOI 11, Grading, first product, version 1
- `EMSR837_AOI12_GRA_PRODUCT_v1.zip`: AOI 12, Grading, first product, version 1
- `EMSR837_AOI13_GRA_MONIT01_v1.zip`: AOI 13, Grading, monitoring 1, version 1
- `EMSR837_AOI13_GRA_PRODUCT_v2.zip`: AOI 13, Grading, first product, version 2
- `EMSR837_AOI14_GRA_PRODUCT_v1.zip`: AOI 14, Grading, first product, version 1
- `EMSR837_AOI16_GRA_PRODUCT_v2.zip`: AOI 16, Grading, first product, version 2
- `EMSR837_AOI17_GRA_PRODUCT_v1.zip`: AOI 17, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr837/emsr837-facilities/collection.json).
