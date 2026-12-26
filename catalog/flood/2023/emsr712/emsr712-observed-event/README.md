# EMSR712 Flood in Lower Saxony region, Germany: observed event (hazard extent)

The observed event (hazard extent) layers (`waterDepthA`, `maximumWaterExtentA`, `waterExtentA`, `observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR712](https://mapping.emergency.copernicus.eu/activations/EMSR712/), Flood in Lower Saxony region, Germany (Flood, Germany): 658,912 features from 71 product package(s), AOI 01 Hase River, 02 Hunte River, 03 Weser River North, 04 Weser River South, 05 Aller River, 06 Leine-Rhume Rivers, 07 Innerste River, 08 Fuhse River, 09 Oker-Schunter Rivers, 10 Berga. Rows by `source_layer`: waterDepthA (516,025), maximumWaterExtentA (61,293), waterExtentA (51,591), and 1 more values (30,003 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR712. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR712] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr712-observed-event.parquet` (GeoParquet), `emsr712-observed-event.pmtiles` (tiles, layer `emsr712-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `value`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `waterDepthA` (516,025), `maximumWaterExtentA` (61,293), `waterExtentA` (51,591), `observedEventA` (30,003) |
| `product_type` | `DEL` (658,912) |
| `event_type` | `<null>` (628,909), `5-Flood` (30,003) |
| `obj_desc` | `Water Depth` (516,025), `Maximum Water Extent` (61,293), `Water Extent` (51,591), `Riverine flood` (29,497) |
| `notation` | `<null>` (516,025), `Not Applicable` (112,297), `Flooded area` (30,003), `Not Analyzed` (586) |
| `det_method` | `Semi-automatic extraction` (657,703), `Automatic extraction` (1,209) |
| `dmg_src_name` | `Not Applicable` (628,909), `Sentinel-1` (14,910), `PAZ-1` (7,071), `COSMO-SkyMed` (6,634) |
| `value` | `0.15 - 0.50` (268,028), `<null>` (142,887), `0.50 - 1.00` (134,607), `1.00 - 2.00` (94,025) |

## Provenance

From the EMS Rapid Mapping API record of EMSR712 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR712_AOI01_DEL_MONIT01_v2.zip`: AOI 01, Delineation, monitoring 1, version 2
- `EMSR712_AOI01_DEL_MONIT02_v2.zip`: AOI 01, Delineation, monitoring 2, version 2
- `EMSR712_AOI01_DEL_MONIT03_v2.zip`: AOI 01, Delineation, monitoring 3, version 2
- `EMSR712_AOI01_DEL_MONIT04_v2.zip`: AOI 01, Delineation, monitoring 4, version 2
- `EMSR712_AOI01_DEL_MONIT05_v2.zip`: AOI 01, Delineation, monitoring 5, version 2
- `EMSR712_AOI01_DEL_MONIT06_v2.zip`: AOI 01, Delineation, monitoring 6, version 2
- `EMSR712_AOI01_DEL_MONIT07_v3.zip`: AOI 01, Delineation, monitoring 7, version 3
- `EMSR712_AOI01_DEL_PRODUCT_v2.zip`: AOI 01, Delineation, first product, version 2
- `EMSR712_AOI02_DEL_MONIT01_v3.zip`: AOI 02, Delineation, monitoring 1, version 3
- `EMSR712_AOI02_DEL_MONIT02_v3.zip`: AOI 02, Delineation, monitoring 2, version 3
- `EMSR712_AOI02_DEL_MONIT03_v2.zip`: AOI 02, Delineation, monitoring 3, version 2
- `EMSR712_AOI02_DEL_MONIT05_v2.zip`: AOI 02, Delineation, monitoring 5, version 2
- `EMSR712_AOI02_DEL_MONIT06_v2.zip`: AOI 02, Delineation, monitoring 6, version 2
- `EMSR712_AOI02_DEL_PRODUCT_v2.zip`: AOI 02, Delineation, first product, version 2
- `EMSR712_AOI03_DEL_MONIT01_v2.zip`: AOI 03, Delineation, monitoring 1, version 2
- `EMSR712_AOI03_DEL_MONIT02_v2.zip`: AOI 03, Delineation, monitoring 2, version 2
- `EMSR712_AOI03_DEL_MONIT03_v2.zip`: AOI 03, Delineation, monitoring 3, version 2
- `EMSR712_AOI03_DEL_MONIT04_v2.zip`: AOI 03, Delineation, monitoring 4, version 2
- `EMSR712_AOI03_DEL_MONIT05_v2.zip`: AOI 03, Delineation, monitoring 5, version 2
- `EMSR712_AOI03_DEL_MONIT06_v3.zip`: AOI 03, Delineation, monitoring 6, version 3
- `EMSR712_AOI03_DEL_MONIT07_v2.zip`: AOI 03, Delineation, monitoring 7, version 2
- `EMSR712_AOI03_DEL_MONIT08_v2.zip`: AOI 03, Delineation, monitoring 8, version 2
- `EMSR712_AOI03_DEL_PRODUCT_v2.zip`: AOI 03, Delineation, first product, version 2
- `EMSR712_AOI04_DEL_MONIT01_v3.zip`: AOI 04, Delineation, monitoring 1, version 3
- `EMSR712_AOI04_DEL_MONIT02_v3.zip`: AOI 04, Delineation, monitoring 2, version 3
- `EMSR712_AOI04_DEL_MONIT03_v4.zip`: AOI 04, Delineation, monitoring 3, version 4
- `EMSR712_AOI04_DEL_MONIT04_v3.zip`: AOI 04, Delineation, monitoring 4, version 3
- `EMSR712_AOI04_DEL_MONIT05_v2.zip`: AOI 04, Delineation, monitoring 5, version 2
- `EMSR712_AOI04_DEL_MONIT06_v2.zip`: AOI 04, Delineation, monitoring 6, version 2
- `EMSR712_AOI04_DEL_PRODUCT_v2.zip`: AOI 04, Delineation, first product, version 2
- `EMSR712_AOI05_DEL_MONIT01_v2.zip`: AOI 05, Delineation, monitoring 1, version 2
- `EMSR712_AOI05_DEL_MONIT02_v2.zip`: AOI 05, Delineation, monitoring 2, version 2
- `EMSR712_AOI05_DEL_MONIT03_v3.zip`: AOI 05, Delineation, monitoring 3, version 3
- `EMSR712_AOI05_DEL_MONIT04_v2.zip`: AOI 05, Delineation, monitoring 4, version 2
- `EMSR712_AOI05_DEL_MONIT05_v2.zip`: AOI 05, Delineation, monitoring 5, version 2
- `EMSR712_AOI05_DEL_MONIT06_v2.zip`: AOI 05, Delineation, monitoring 6, version 2
- `EMSR712_AOI05_DEL_MONIT07_v2.zip`: AOI 05, Delineation, monitoring 7, version 2
- `EMSR712_AOI05_DEL_MONIT08_v2.zip`: AOI 05, Delineation, monitoring 8, version 2
- `EMSR712_AOI05_DEL_PRODUCT_v2.zip`: AOI 05, Delineation, first product, version 2
- `EMSR712_AOI06_DEL_MONIT01_v3.zip`: AOI 06, Delineation, monitoring 1, version 3
- `EMSR712_AOI06_DEL_MONIT02_v3.zip`: AOI 06, Delineation, monitoring 2, version 3
- `EMSR712_AOI06_DEL_MONIT03_v3.zip`: AOI 06, Delineation, monitoring 3, version 3
- `EMSR712_AOI06_DEL_MONIT04_v4.zip`: AOI 06, Delineation, monitoring 4, version 4
- `EMSR712_AOI06_DEL_MONIT05_v2.zip`: AOI 06, Delineation, monitoring 5, version 2
- `EMSR712_AOI06_DEL_MONIT06_v2.zip`: AOI 06, Delineation, monitoring 6, version 2
- `EMSR712_AOI06_DEL_MONIT07_v2.zip`: AOI 06, Delineation, monitoring 7, version 2
- `EMSR712_AOI06_DEL_PRODUCT_v3.zip`: AOI 06, Delineation, first product, version 3
- `EMSR712_AOI07_DEL_MONIT01_v3.zip`: AOI 07, Delineation, monitoring 1, version 3
- `EMSR712_AOI07_DEL_MONIT02_v3.zip`: AOI 07, Delineation, monitoring 2, version 3
- `EMSR712_AOI07_DEL_MONIT03_v3.zip`: AOI 07, Delineation, monitoring 3, version 3
- `EMSR712_AOI07_DEL_MONIT04_v2.zip`: AOI 07, Delineation, monitoring 4, version 2
- `EMSR712_AOI07_DEL_MONIT05_v3.zip`: AOI 07, Delineation, monitoring 5, version 3
- `EMSR712_AOI07_DEL_MONIT06_v3.zip`: AOI 07, Delineation, monitoring 6, version 3
- `EMSR712_AOI07_DEL_PRODUCT_v3.zip`: AOI 07, Delineation, first product, version 3
- `EMSR712_AOI08_DEL_MONIT01_v3.zip`: AOI 08, Delineation, monitoring 1, version 3
- `EMSR712_AOI08_DEL_MONIT02_v2.zip`: AOI 08, Delineation, monitoring 2, version 2
- `EMSR712_AOI08_DEL_MONIT03_v3.zip`: AOI 08, Delineation, monitoring 3, version 3
- `EMSR712_AOI08_DEL_MONIT04_v2.zip`: AOI 08, Delineation, monitoring 4, version 2
- `EMSR712_AOI08_DEL_MONIT05_v2.zip`: AOI 08, Delineation, monitoring 5, version 2
- `EMSR712_AOI08_DEL_MONIT06_v2.zip`: AOI 08, Delineation, monitoring 6, version 2
- `EMSR712_AOI08_DEL_MONIT07_v2.zip`: AOI 08, Delineation, monitoring 7, version 2
- `EMSR712_AOI08_DEL_PRODUCT_v3.zip`: AOI 08, Delineation, first product, version 3
- `EMSR712_AOI09_DEL_MONIT01_v2.zip`: AOI 09, Delineation, monitoring 1, version 2
- `EMSR712_AOI09_DEL_MONIT02_v3.zip`: AOI 09, Delineation, monitoring 2, version 3
- `EMSR712_AOI09_DEL_MONIT03_v3.zip`: AOI 09, Delineation, monitoring 3, version 3
- `EMSR712_AOI09_DEL_MONIT04_v3.zip`: AOI 09, Delineation, monitoring 4, version 3
- `EMSR712_AOI09_DEL_MONIT05_v2.zip`: AOI 09, Delineation, monitoring 5, version 2
- `EMSR712_AOI09_DEL_PRODUCT_v2.zip`: AOI 09, Delineation, first product, version 2
- `EMSR712_AOI10_DEL_MONIT01_v3.zip`: AOI 10, Delineation, monitoring 1, version 3
- `EMSR712_AOI10_DEL_MONIT03_v2.zip`: AOI 10, Delineation, monitoring 3, version 2
- `EMSR712_AOI10_DEL_PRODUCT_v2.zip`: AOI 10, Delineation, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr712/emsr712-observed-event/collection.json).
