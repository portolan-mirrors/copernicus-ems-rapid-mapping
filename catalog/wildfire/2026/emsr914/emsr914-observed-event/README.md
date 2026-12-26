# EMSR914 Wildfire in Serbia: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR914](https://mapping.emergency.copernicus.eu/activations/EMSR914/), Wildfire in Serbia (Wildfire, Serbia): 23,840 features from 40 product package(s), AOI 01 Kraljevo-Maglic-Stolovi Mountain, 02 Kovin-Deliblato Sands, 03 Zajecar-Gabrovnica, 04 Lukovo. Rows by `notation`: Burnt area (23,154), Active Flames (646), Fire Fronts (40). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR914. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR914] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr914-observed-event.parquet` (GeoParquet), `emsr914-observed-event.pmtiles` (tiles, layer `emsr914-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (23,154), `observedEventP` (646), `observedEventL` (40) |
| `product_type` | `DEL` (22,976), `GRA` (549), `FEP` (315) |
| `event_type` | `8-Wildfire` (23,840) |
| `obj_desc` | `Forest Fire` (23,840) |
| `notation` | `Burnt area` (23,154), `Active Flames` (646), `Fire Fronts` (40) |
| `det_method` | `Semi-automatic extraction` (15,914), `Photo-interpretation` (7,925), `Automatic extraction` (1) |
| `dmg_src_name` | `Legion` (20,712), `SPOT-6-7` (2,162), `Sentinel-2` (849), `GeoSat-2` (117) |

## Provenance

From the EMS Rapid Mapping API record of EMSR914 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR914_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR914_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR914_AOI01_DEL_MONIT03_v1.zip`: AOI 01, Delineation, monitoring 3, version 1
- `EMSR914_AOI01_DEL_MONIT04_v1.zip`: AOI 01, Delineation, monitoring 4, version 1
- `EMSR914_AOI01_DEL_MONIT05_v1.zip`: AOI 01, Delineation, monitoring 5, version 1
- `EMSR914_AOI01_DEL_MONIT06_v1.zip`: AOI 01, Delineation, monitoring 6, version 1
- `EMSR914_AOI01_DEL_MONIT07_v1.zip`: AOI 01, Delineation, monitoring 7, version 1
- `EMSR914_AOI01_DEL_MONIT08_v1.zip`: AOI 01, Delineation, monitoring 8, version 1
- `EMSR914_AOI01_DEL_MONIT09_v1.zip`: AOI 01, Delineation, monitoring 9, version 1
- `EMSR914_AOI01_DEL_MONIT10_v1.zip`: AOI 01, Delineation, monitoring 10, version 1
- `EMSR914_AOI01_DEL_MONIT11_v1.zip`: AOI 01, Delineation, monitoring 11, version 1
- `EMSR914_AOI01_DEL_MONIT12_v1.zip`: AOI 01, Delineation, monitoring 12, version 1
- `EMSR914_AOI01_DEL_MONIT13_v1.zip`: AOI 01, Delineation, monitoring 13, version 1
- `EMSR914_AOI01_DEL_MONIT14_v1.zip`: AOI 01, Delineation, monitoring 14, version 1
- `EMSR914_AOI01_DEL_MONIT15_v1.zip`: AOI 01, Delineation, monitoring 15, version 1
- `EMSR914_AOI01_DEL_MONIT16_v1.zip`: AOI 01, Delineation, monitoring 16, version 1
- `EMSR914_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR914_AOI01_FEP_PRODUCT_v1.zip`: AOI 01, First Estimate, first product, version 1
- `EMSR914_AOI02_DEL_MONIT01_v1.zip`: AOI 02, Delineation, monitoring 1, version 1
- `EMSR914_AOI02_DEL_MONIT02_v1.zip`: AOI 02, Delineation, monitoring 2, version 1
- `EMSR914_AOI02_DEL_MONIT03_v1.zip`: AOI 02, Delineation, monitoring 3, version 1
- `EMSR914_AOI02_DEL_MONIT04_v1.zip`: AOI 02, Delineation, monitoring 4, version 1
- `EMSR914_AOI02_DEL_MONIT05_v1.zip`: AOI 02, Delineation, monitoring 5, version 1
- `EMSR914_AOI02_DEL_MONIT06_v1.zip`: AOI 02, Delineation, monitoring 6, version 1
- `EMSR914_AOI02_DEL_MONIT07_v1.zip`: AOI 02, Delineation, monitoring 7, version 1
- `EMSR914_AOI02_DEL_MONIT08_v2.zip`: AOI 02, Delineation, monitoring 8, version 2
- `EMSR914_AOI02_DEL_MONIT09_v1.zip`: AOI 02, Delineation, monitoring 9, version 1
- `EMSR914_AOI02_DEL_MONIT10_v1.zip`: AOI 02, Delineation, monitoring 10, version 1
- `EMSR914_AOI02_DEL_MONIT11_v1.zip`: AOI 02, Delineation, monitoring 11, version 1
- `EMSR914_AOI02_DEL_MONIT12_v1.zip`: AOI 02, Delineation, monitoring 12, version 1
- `EMSR914_AOI02_DEL_MONIT13_v2.zip`: AOI 02, Delineation, monitoring 13, version 2
- `EMSR914_AOI02_DEL_MONIT14_v1.zip`: AOI 02, Delineation, monitoring 14, version 1
- `EMSR914_AOI02_DEL_MONIT15_v1.zip`: AOI 02, Delineation, monitoring 15, version 1
- `EMSR914_AOI02_DEL_PRODUCT_v1.zip`: AOI 02, Delineation, first product, version 1
- `EMSR914_AOI02_FEP_PRODUCT_v2.zip`: AOI 02, First Estimate, first product, version 2
- `EMSR914_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR914_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR914_AOI04_DEL_MONIT01_v1.zip`: AOI 04, Delineation, monitoring 1, version 1
- `EMSR914_AOI04_DEL_PRODUCT_v1.zip`: AOI 04, Delineation, first product, version 1
- `EMSR914_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1

Not mirrored (the backend answered an error): `EMSR914_AOI01_GRA_PRODUCT_v2.zip`.

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr914/emsr914-observed-event/collection.json).
