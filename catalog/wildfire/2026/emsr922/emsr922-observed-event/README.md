# EMSR922 Wildfire in Montenegro and Bosnia and Herzegovina: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `observedEventL`, `previousObservedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR922](https://mapping.emergency.copernicus.eu/activations/EMSR922/), Wildfire in Montenegro and Bosnia and Herzegovina (Wildfire, Bosnia and Herzegovina, Montenegro): 51,134 features from 64 product package(s), AOI 01 Strasevina, 02 Gjerana, 03 Maganik i Velje duboko, 04 Klopot Momce i Krzanja, 05 Krstac. Rows by `notation`: Burnt area (50,123), Active Flames (905), Fire Fronts (82), and 1 more values (24 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR922. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR922] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr922-observed-event.parquet` (GeoParquet), `emsr922-observed-event.pmtiles` (tiles, layer `emsr922-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (50,123), `observedEventP` (905), `observedEventL` (82), `previousObservedEventA` (24) |
| `product_type` | `DEL` (49,786), `GRA` (1,034), `FEP` (314) |
| `event_type` | `8-Wildfire` (51,134) |
| `obj_desc` | `Forest Fire` (47,630), `Land fire: Brush, bush, Pasture` (3,504) |
| `notation` | `Burnt area` (50,123), `Active Flames` (905), `Fire Fronts` (82), `Previous burnt area` (24) |
| `det_method` | `Semi-automatic extraction` (49,886), `Photo-interpretation` (1,248) |
| `dmg_src_name` | `Legion` (35,446), `WorldView-3` (7,795), `Sentinel-2` (4,208), `SPOT-6-7` (1,622) |

## Provenance

From the EMS Rapid Mapping API record of EMSR922 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR922_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR922_AOI01_DEL_MONIT02_v2.zip`: AOI 01, Delineation, monitoring 2, version 2
- `EMSR922_AOI01_DEL_MONIT03_v2.zip`: AOI 01, Delineation, monitoring 3, version 2
- `EMSR922_AOI01_DEL_MONIT04_v1.zip`: AOI 01, Delineation, monitoring 4, version 1
- `EMSR922_AOI01_DEL_MONIT05_v1.zip`: AOI 01, Delineation, monitoring 5, version 1
- `EMSR922_AOI01_DEL_MONIT06_v2.zip`: AOI 01, Delineation, monitoring 6, version 2
- `EMSR922_AOI01_DEL_MONIT07_v1.zip`: AOI 01, Delineation, monitoring 7, version 1
- `EMSR922_AOI01_DEL_MONIT08_v1.zip`: AOI 01, Delineation, monitoring 8, version 1
- `EMSR922_AOI01_DEL_MONIT09_v1.zip`: AOI 01, Delineation, monitoring 9, version 1
- `EMSR922_AOI01_DEL_MONIT10_v1.zip`: AOI 01, Delineation, monitoring 10, version 1
- `EMSR922_AOI01_DEL_MONIT11_v1.zip`: AOI 01, Delineation, monitoring 11, version 1
- `EMSR922_AOI01_DEL_MONIT12_v1.zip`: AOI 01, Delineation, monitoring 12, version 1
- `EMSR922_AOI01_DEL_MONIT13_v1.zip`: AOI 01, Delineation, monitoring 13, version 1
- `EMSR922_AOI01_DEL_MONIT14_v1.zip`: AOI 01, Delineation, monitoring 14, version 1
- `EMSR922_AOI01_DEL_MONIT15_v1.zip`: AOI 01, Delineation, monitoring 15, version 1
- `EMSR922_AOI01_DEL_MONIT16_v1.zip`: AOI 01, Delineation, monitoring 16, version 1
- `EMSR922_AOI01_DEL_MONIT17_v1.zip`: AOI 01, Delineation, monitoring 17, version 1
- `EMSR922_AOI01_DEL_MONIT18_v1.zip`: AOI 01, Delineation, monitoring 18, version 1
- `EMSR922_AOI01_DEL_MONIT19_v1.zip`: AOI 01, Delineation, monitoring 19, version 1
- `EMSR922_AOI01_DEL_MONIT20_v1.zip`: AOI 01, Delineation, monitoring 20, version 1
- `EMSR922_AOI01_DEL_MONIT21_v1.zip`: AOI 01, Delineation, monitoring 21, version 1
- `EMSR922_AOI01_DEL_MONIT22_v1.zip`: AOI 01, Delineation, monitoring 22, version 1
- `EMSR922_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR922_AOI02_DEL_MONIT01_v1.zip`: AOI 02, Delineation, monitoring 1, version 1
- `EMSR922_AOI02_DEL_MONIT02_v1.zip`: AOI 02, Delineation, monitoring 2, version 1
- `EMSR922_AOI02_DEL_PRODUCT_v1.zip`: AOI 02, Delineation, first product, version 1
- `EMSR922_AOI02_FEP_PRODUCT_v1.zip`: AOI 02, First Estimate, first product, version 1
- `EMSR922_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR922_AOI03_DEL_MONIT01_v1.zip`: AOI 03, Delineation, monitoring 1, version 1
- `EMSR922_AOI03_DEL_MONIT02_v1.zip`: AOI 03, Delineation, monitoring 2, version 1
- `EMSR922_AOI03_DEL_MONIT03_v1.zip`: AOI 03, Delineation, monitoring 3, version 1
- `EMSR922_AOI03_DEL_MONIT04_v1.zip`: AOI 03, Delineation, monitoring 4, version 1
- `EMSR922_AOI03_DEL_MONIT05_v1.zip`: AOI 03, Delineation, monitoring 5, version 1
- `EMSR922_AOI03_DEL_MONIT06_v1.zip`: AOI 03, Delineation, monitoring 6, version 1
- `EMSR922_AOI03_DEL_MONIT07_v1.zip`: AOI 03, Delineation, monitoring 7, version 1
- `EMSR922_AOI03_DEL_MONIT08_v1.zip`: AOI 03, Delineation, monitoring 8, version 1
- `EMSR922_AOI03_DEL_MONIT09_v1.zip`: AOI 03, Delineation, monitoring 9, version 1
- `EMSR922_AOI03_DEL_MONIT10_v1.zip`: AOI 03, Delineation, monitoring 10, version 1
- `EMSR922_AOI03_DEL_PRODUCT_v1.zip`: AOI 03, Delineation, first product, version 1
- `EMSR922_AOI03_FEP_PRODUCT_v1.zip`: AOI 03, First Estimate, first product, version 1
- `EMSR922_AOI04_DEL_MONIT01_v1.zip`: AOI 04, Delineation, monitoring 1, version 1
- `EMSR922_AOI04_DEL_MONIT02_v1.zip`: AOI 04, Delineation, monitoring 2, version 1
- `EMSR922_AOI04_DEL_MONIT03_v1.zip`: AOI 04, Delineation, monitoring 3, version 1
- `EMSR922_AOI04_DEL_MONIT04_v1.zip`: AOI 04, Delineation, monitoring 4, version 1
- `EMSR922_AOI04_DEL_MONIT05_v1.zip`: AOI 04, Delineation, monitoring 5, version 1
- `EMSR922_AOI04_DEL_MONIT06_v1.zip`: AOI 04, Delineation, monitoring 6, version 1
- `EMSR922_AOI04_DEL_MONIT07_v1.zip`: AOI 04, Delineation, monitoring 7, version 1
- `EMSR922_AOI04_DEL_PRODUCT_v1.zip`: AOI 04, Delineation, first product, version 1
- `EMSR922_AOI04_FEP_PRODUCT_v1.zip`: AOI 04, First Estimate, first product, version 1
- `EMSR922_AOI04_GRA_MONIT01_v1.zip`: AOI 04, Grading, monitoring 1, version 1
- `EMSR922_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR922_AOI05_DEL_MONIT01_v1.zip`: AOI 05, Delineation, monitoring 1, version 1
- `EMSR922_AOI05_DEL_MONIT02_v1.zip`: AOI 05, Delineation, monitoring 2, version 1
- `EMSR922_AOI05_DEL_MONIT03_v1.zip`: AOI 05, Delineation, monitoring 3, version 1
- `EMSR922_AOI05_DEL_MONIT04_v1.zip`: AOI 05, Delineation, monitoring 4, version 1
- `EMSR922_AOI05_DEL_MONIT05_v1.zip`: AOI 05, Delineation, monitoring 5, version 1
- `EMSR922_AOI05_DEL_MONIT06_v1.zip`: AOI 05, Delineation, monitoring 6, version 1
- `EMSR922_AOI05_DEL_MONIT07_v1.zip`: AOI 05, Delineation, monitoring 7, version 1
- `EMSR922_AOI05_DEL_MONIT08_v1.zip`: AOI 05, Delineation, monitoring 8, version 1
- `EMSR922_AOI05_DEL_MONIT09_v1.zip`: AOI 05, Delineation, monitoring 9, version 1
- `EMSR922_AOI05_DEL_MONIT10_v1.zip`: AOI 05, Delineation, monitoring 10, version 1
- `EMSR922_AOI05_DEL_MONIT11_v1.zip`: AOI 05, Delineation, monitoring 11, version 1
- `EMSR922_AOI05_DEL_PRODUCT_v2.zip`: AOI 05, Delineation, first product, version 2
- `EMSR922_AOI05_FEP_PRODUCT_v1.zip`: AOI 05, First Estimate, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr922/emsr922-observed-event/collection.json).
