# EMSR837 Wildfires in West Spain: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `observedEventL`, `previousObservedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR837](https://mapping.emergency.copernicus.eu/activations/EMSR837/), Wildfires in West Spain (Wildfire, Spain): 70,740 features from 68 product package(s), AOI 01 Ourense Province, 02 Odollo, 03 Portilla de la Reina, 04 Villablino, 05 Jimenez de Jamuz, 06 Ferreruela, 07 Plasencia, 08 Llerena, 09 Paradina, 10 San Bartolome de Pinares, 11 El Herradon, 12 A Gudina, 13 Verin, 14 Monforte De Lemos, 15 Garano, 16 Canalejas, 17 San Cristobal de los Mochuelos. Rows by `notation`: Burnt area (68,526), Active Flames (1,651), Fire Fronts (538), and 1 more values (25 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR837. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR837] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr837-observed-event.parquet` (GeoParquet), `emsr837-observed-event.pmtiles` (tiles, layer `emsr837-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (68,526), `observedEventP` (1,651), `observedEventL` (538), `previousObservedEventA` (25) |
| `product_type` | `DEL` (51,061), `GRA` (19,394), `FEP` (285) |
| `event_type` | `8-Wildfire` (70,740) |
| `obj_desc` | `Forest Fire` (69,164), `Land fire: Brush, bush, Pasture` (1,576) |
| `notation` | `Burnt area` (68,526), `Active Flames` (1,651), `Fire Fronts` (538), `Previous burnt area` (25) |
| `det_method` | `Semi-automatic extraction` (66,410), `Automatic extraction` (2,222), `Photo-interpretation` (2,108) |
| `dmg_src_name` | `WorldView-2` (20,730), `SPOT-6-7` (17,140), `Sentinel-2` (13,605), `Legion` (8,986) |

## Provenance

From the EMS Rapid Mapping API record of EMSR837 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR837_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR837_AOI01_DEL_MONIT02_v2.zip`: AOI 01, Delineation, monitoring 2, version 2
- `EMSR837_AOI01_DEL_MONIT03_v2.zip`: AOI 01, Delineation, monitoring 3, version 2
- `EMSR837_AOI01_DEL_MONIT04_v2.zip`: AOI 01, Delineation, monitoring 4, version 2
- `EMSR837_AOI01_DEL_MONIT05_v2.zip`: AOI 01, Delineation, monitoring 5, version 2
- `EMSR837_AOI01_DEL_MONIT06_v2.zip`: AOI 01, Delineation, monitoring 6, version 2
- `EMSR837_AOI01_DEL_MONIT07_v1.zip`: AOI 01, Delineation, monitoring 7, version 1
- `EMSR837_AOI01_DEL_MONIT08_v2.zip`: AOI 01, Delineation, monitoring 8, version 2
- `EMSR837_AOI01_DEL_MONIT09_v2.zip`: AOI 01, Delineation, monitoring 9, version 2
- `EMSR837_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR837_AOI01_FEP_PRODUCT_v1.zip`: AOI 01, First Estimate, first product, version 1
- `EMSR837_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR837_AOI02_DEL_MONIT01_v1.zip`: AOI 02, Delineation, monitoring 1, version 1
- `EMSR837_AOI02_DEL_MONIT02_v1.zip`: AOI 02, Delineation, monitoring 2, version 1
- `EMSR837_AOI02_DEL_MONIT03_v2.zip`: AOI 02, Delineation, monitoring 3, version 2
- `EMSR837_AOI02_DEL_MONIT04_v2.zip`: AOI 02, Delineation, monitoring 4, version 2
- `EMSR837_AOI02_DEL_MONIT05_v2.zip`: AOI 02, Delineation, monitoring 5, version 2
- `EMSR837_AOI02_DEL_MONIT07_v1.zip`: AOI 02, Delineation, monitoring 7, version 1
- `EMSR837_AOI02_DEL_PRODUCT_v3.zip`: AOI 02, Delineation, first product, version 3
- `EMSR837_AOI02_GRA_MONIT01_v2.zip`: AOI 02, Grading, monitoring 1, version 2
- `EMSR837_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR837_AOI03_DEL_MONIT01_v1.zip`: AOI 03, Delineation, monitoring 1, version 1
- `EMSR837_AOI03_DEL_MONIT02_v1.zip`: AOI 03, Delineation, monitoring 2, version 1
- `EMSR837_AOI03_DEL_MONIT03_v1.zip`: AOI 03, Delineation, monitoring 3, version 1
- `EMSR837_AOI03_DEL_MONIT04_v1.zip`: AOI 03, Delineation, monitoring 4, version 1
- `EMSR837_AOI03_DEL_MONIT05_v1.zip`: AOI 03, Delineation, monitoring 5, version 1
- `EMSR837_AOI03_DEL_MONIT06_v2.zip`: AOI 03, Delineation, monitoring 6, version 2
- `EMSR837_AOI03_DEL_MONIT07_v1.zip`: AOI 03, Delineation, monitoring 7, version 1
- `EMSR837_AOI03_DEL_MONIT08_v1.zip`: AOI 03, Delineation, monitoring 8, version 1
- `EMSR837_AOI03_DEL_MONIT09_v2.zip`: AOI 03, Delineation, monitoring 9, version 2
- `EMSR837_AOI03_DEL_MONIT10_v1.zip`: AOI 03, Delineation, monitoring 10, version 1
- `EMSR837_AOI03_DEL_PRODUCT_v2.zip`: AOI 03, Delineation, first product, version 2
- `EMSR837_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR837_AOI04_DEL_MONIT01_v1.zip`: AOI 04, Delineation, monitoring 1, version 1
- `EMSR837_AOI04_DEL_MONIT02_v1.zip`: AOI 04, Delineation, monitoring 2, version 1
- `EMSR837_AOI04_DEL_MONIT03_v2.zip`: AOI 04, Delineation, monitoring 3, version 2
- `EMSR837_AOI04_DEL_MONIT04_v3.zip`: AOI 04, Delineation, monitoring 4, version 3
- `EMSR837_AOI04_DEL_MONIT05_v1.zip`: AOI 04, Delineation, monitoring 5, version 1
- `EMSR837_AOI04_DEL_MONIT06_v2.zip`: AOI 04, Delineation, monitoring 6, version 2
- `EMSR837_AOI04_DEL_MONIT07_v1.zip`: AOI 04, Delineation, monitoring 7, version 1
- `EMSR837_AOI04_DEL_MONIT08_v2.zip`: AOI 04, Delineation, monitoring 8, version 2
- `EMSR837_AOI04_DEL_PRODUCT_v1.zip`: AOI 04, Delineation, first product, version 1
- `EMSR837_AOI04_GRA_MONIT01_v1.zip`: AOI 04, Grading, monitoring 1, version 1
- `EMSR837_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR837_AOI05_DEL_PRODUCT_v1.zip`: AOI 05, Delineation, first product, version 1
- `EMSR837_AOI05_GRA_PRODUCT_v3.zip`: AOI 05, Grading, first product, version 3
- `EMSR837_AOI06_DEL_PRODUCT_v2.zip`: AOI 06, Delineation, first product, version 2
- `EMSR837_AOI06_GRA_PRODUCT_v3.zip`: AOI 06, Grading, first product, version 3
- `EMSR837_AOI07_DEL_MONIT01_v1.zip`: AOI 07, Delineation, monitoring 1, version 1
- `EMSR837_AOI07_DEL_MONIT02_v1.zip`: AOI 07, Delineation, monitoring 2, version 1
- `EMSR837_AOI07_DEL_PRODUCT_v1.zip`: AOI 07, Delineation, first product, version 1
- `EMSR837_AOI07_GRA_PRODUCT_v1.zip`: AOI 07, Grading, first product, version 1
- `EMSR837_AOI08_DEL_PRODUCT_v1.zip`: AOI 08, Delineation, first product, version 1
- `EMSR837_AOI08_GRA_PRODUCT_v1.zip`: AOI 08, Grading, first product, version 1
- `EMSR837_AOI09_GRA_PRODUCT_v1.zip`: AOI 09, Grading, first product, version 1
- `EMSR837_AOI10_GRA_PRODUCT_v1.zip`: AOI 10, Grading, first product, version 1
- `EMSR837_AOI11_GRA_PRODUCT_v1.zip`: AOI 11, Grading, first product, version 1
- `EMSR837_AOI12_GRA_PRODUCT_v1.zip`: AOI 12, Grading, first product, version 1
- `EMSR837_AOI13_GRA_MONIT01_v1.zip`: AOI 13, Grading, monitoring 1, version 1
- `EMSR837_AOI13_GRA_PRODUCT_v2.zip`: AOI 13, Grading, first product, version 2
- `EMSR837_AOI14_DEL_PRODUCT_v1.zip`: AOI 14, Delineation, first product, version 1
- `EMSR837_AOI14_GRA_PRODUCT_v1.zip`: AOI 14, Grading, first product, version 1
- `EMSR837_AOI15_DEL_PRODUCT_v1.zip`: AOI 15, Delineation, first product, version 1
- `EMSR837_AOI15_GRA_PRODUCT_v1.zip`: AOI 15, Grading, first product, version 1
- `EMSR837_AOI16_DEL_PRODUCT_v1.zip`: AOI 16, Delineation, first product, version 1
- `EMSR837_AOI16_GRA_PRODUCT_v2.zip`: AOI 16, Grading, first product, version 2
- `EMSR837_AOI17_DEL_PRODUCT_v1.zip`: AOI 17, Delineation, first product, version 1
- `EMSR837_AOI17_GRA_PRODUCT_v1.zip`: AOI 17, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr837/emsr837-observed-event/collection.json).
