# EMSR727 Wildfires in Guatemala: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `previousObservedEventA`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR727](https://mapping.emergency.copernicus.eu/activations/EMSR727/), Wildfires in Guatemala (Wildfire, Guatemala): 14,713 features from 33 product package(s), AOI 01 Chahal, 02 La Quinta, 03 Paso Caballos, 04 El Peru, 05 Sierra del Lacandon, 06 La Union Barrios, 08 Jacaltenango. Rows by `notation`: Burnt area (14,048), Active Flames (456), Previous burnt area (168), and 1 more values (41 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR727. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR727] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr727-observed-event.parquet` (GeoParquet), `emsr727-observed-event.pmtiles` (tiles, layer `emsr727-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (14,048), `observedEventP` (456), `previousObservedEventA` (168), `observedEventL` (41) |
| `product_type` | `DEL` (13,026), `GRA` (1,687) |
| `event_type` | `8-Wildfire` (14,713) |
| `obj_desc` | `Forest Fire` (14,579), `Land fire: Brush, bush, Pasture` (134) |
| `notation` | `Burnt area` (14,048), `Active Flames` (456), `Previous burnt area` (168), `Fire Fronts` (41) |
| `det_method` | `Semi-automatic extraction` (11,506), `Photo-interpretation` (3,207) |
| `dmg_src_name` | `Sentinel-2` (5,758), `SPOT-6-7` (4,399), `WorldView-3` (2,060), `Pleiades-1A-1B` (1,756) |

## Provenance

From the EMS Rapid Mapping API record of EMSR727 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR727_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR727_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR727_AOI01_DEL_MONIT03_v1.zip`: AOI 01, Delineation, monitoring 3, version 1
- `EMSR727_AOI01_DEL_PRODUCT_v2.zip`: AOI 01, Delineation, first product, version 2
- `EMSR727_AOI02_DEL_MONIT01_v1.zip`: AOI 02, Delineation, monitoring 1, version 1
- `EMSR727_AOI02_DEL_PRODUCT_v1.zip`: AOI 02, Delineation, first product, version 1
- `EMSR727_AOI03_DEL_MONIT01_v1.zip`: AOI 03, Delineation, monitoring 1, version 1
- `EMSR727_AOI03_DEL_MONIT02_v1.zip`: AOI 03, Delineation, monitoring 2, version 1
- `EMSR727_AOI03_DEL_MONIT03_v1.zip`: AOI 03, Delineation, monitoring 3, version 1
- `EMSR727_AOI03_DEL_MONIT04_v1.zip`: AOI 03, Delineation, monitoring 4, version 1
- `EMSR727_AOI03_DEL_MONIT05_v1.zip`: AOI 03, Delineation, monitoring 5, version 1
- `EMSR727_AOI03_DEL_MONIT06_v1.zip`: AOI 03, Delineation, monitoring 6, version 1
- `EMSR727_AOI03_DEL_MONIT07_v1.zip`: AOI 03, Delineation, monitoring 7, version 1
- `EMSR727_AOI03_DEL_MONIT08_v1.zip`: AOI 03, Delineation, monitoring 8, version 1
- `EMSR727_AOI03_DEL_PRODUCT_v1.zip`: AOI 03, Delineation, first product, version 1
- `EMSR727_AOI04_DEL_MONIT01_v1.zip`: AOI 04, Delineation, monitoring 1, version 1
- `EMSR727_AOI04_DEL_MONIT02_v1.zip`: AOI 04, Delineation, monitoring 2, version 1
- `EMSR727_AOI04_DEL_MONIT03_v1.zip`: AOI 04, Delineation, monitoring 3, version 1
- `EMSR727_AOI04_DEL_MONIT04_v1.zip`: AOI 04, Delineation, monitoring 4, version 1
- `EMSR727_AOI04_DEL_MONIT05_v1.zip`: AOI 04, Delineation, monitoring 5, version 1
- `EMSR727_AOI04_DEL_MONIT06_v1.zip`: AOI 04, Delineation, monitoring 6, version 1
- `EMSR727_AOI04_DEL_PRODUCT_v1.zip`: AOI 04, Delineation, first product, version 1
- `EMSR727_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR727_AOI05_DEL_MONIT01_v1.zip`: AOI 05, Delineation, monitoring 1, version 1
- `EMSR727_AOI05_DEL_MONIT02_v1.zip`: AOI 05, Delineation, monitoring 2, version 1
- `EMSR727_AOI05_DEL_MONIT03_v1.zip`: AOI 05, Delineation, monitoring 3, version 1
- `EMSR727_AOI05_DEL_MONIT04_v1.zip`: AOI 05, Delineation, monitoring 4, version 1
- `EMSR727_AOI05_DEL_PRODUCT_v1.zip`: AOI 05, Delineation, first product, version 1
- `EMSR727_AOI06_DEL_MONIT01_v1.zip`: AOI 06, Delineation, monitoring 1, version 1
- `EMSR727_AOI06_DEL_MONIT02_v1.zip`: AOI 06, Delineation, monitoring 2, version 1
- `EMSR727_AOI06_DEL_PRODUCT_v1.zip`: AOI 06, Delineation, first product, version 1
- `EMSR727_AOI08_DEL_PRODUCT_v1.zip`: AOI 08, Delineation, first product, version 1
- `EMSR727_AOI08_GRA_PRODUCT_v1.zip`: AOI 08, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr727/emsr727-observed-event/collection.json).
