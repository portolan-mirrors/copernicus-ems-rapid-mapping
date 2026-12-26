# EMSR900 Wildfire in Central Spain: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR900](https://mapping.emergency.copernicus.eu/activations/EMSR900/), Wildfire in Central Spain (Wildfire, Spain): 50,010 features from 18 product package(s), AOI 01 Brieva, 02 Villa del Prado, 03 La Atalaya, 04 Piedralaves, 05 San Martin de Valdeiglesias, 06 Navas del Rey, 07 La Rinconada. Rows by `notation`: Burnt area (49,951), Active Flames (43), Fire Fronts (16). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR900. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR900] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr900-observed-event.parquet` (GeoParquet), `emsr900-observed-event.pmtiles` (tiles, layer `emsr900-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (49,951), `observedEventP` (43), `observedEventL` (16) |
| `product_type` | `DEL` (39,127), `GRA` (9,983), `FEP` (900) |
| `event_type` | `8-Wildfire` (50,010) |
| `obj_desc` | `Forest Fire` (50,010) |
| `notation` | `Burnt area` (49,951), `Active Flames` (43), `Fire Fronts` (16) |
| `det_method` | `Semi-automatic extraction` (49,052), `Photo-interpretation` (958) |
| `dmg_src_name` | `WorldView-2` (25,328), `SPOT-6-7` (8,109), `Legion` (7,402), `Sentinel-2` (6,376) |

## Provenance

From the EMS Rapid Mapping API record of EMSR900 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR900_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR900_AOI01_FEP_PRODUCT_v1.zip`: AOI 01, First Estimate, first product, version 1
- `EMSR900_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR900_AOI02_DEL_MONIT01_v1.zip`: AOI 02, Delineation, monitoring 1, version 1
- `EMSR900_AOI02_DEL_MONIT02_v1.zip`: AOI 02, Delineation, monitoring 2, version 1
- `EMSR900_AOI02_DEL_PRODUCT_v1.zip`: AOI 02, Delineation, first product, version 1
- `EMSR900_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR900_AOI03_DEL_MONIT01_v2.zip`: AOI 03, Delineation, monitoring 1, version 2
- `EMSR900_AOI03_DEL_MONIT02_v1.zip`: AOI 03, Delineation, monitoring 2, version 1
- `EMSR900_AOI03_DEL_MONIT03_v1.zip`: AOI 03, Delineation, monitoring 3, version 1
- `EMSR900_AOI03_DEL_MONIT04_v1.zip`: AOI 03, Delineation, monitoring 4, version 1
- `EMSR900_AOI03_DEL_PRODUCT_v1.zip`: AOI 03, Delineation, first product, version 1
- `EMSR900_AOI04_GRA_MONIT01_v1.zip`: AOI 04, Grading, monitoring 1, version 1
- `EMSR900_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR900_AOI05_GRA_MONIT01_v1.zip`: AOI 05, Grading, monitoring 1, version 1
- `EMSR900_AOI05_GRA_PRODUCT_v1.zip`: AOI 05, Grading, first product, version 1
- `EMSR900_AOI06_GRA_PRODUCT_v1.zip`: AOI 06, Grading, first product, version 1
- `EMSR900_AOI07_GRA_PRODUCT_v1.zip`: AOI 07, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr900/emsr900-observed-event/collection.json).
