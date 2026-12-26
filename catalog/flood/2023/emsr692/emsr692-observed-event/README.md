# EMSR692 Flood in Greece: observed event (hazard extent)

The observed event (hazard extent) layers (`waterDepthA`, `observedEventA`, `maximumWaterExtentA`, `waterExtentA`, `observedEventP`) of the Copernicus EMS Rapid Mapping activation [EMSR692](https://mapping.emergency.copernicus.eu/activations/EMSR692/), Flood in Greece (Flood, Greece): 158,449 features from 28 product package(s), AOI 01 Magnesia, 02 Palamas, 03 Larissa, 04 Stefanovikio, 05 Karditsa, 06 Keramidi, 07 Kalamaki. Rows by `source_layer`: waterDepthA (90,599), observedEventA (32,030), maximumWaterExtentA (20,537), and 2 more values (15,283 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR692. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR692] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr692-observed-event.parquet` (GeoParquet), `emsr692-observed-event.pmtiles` (tiles, layer `emsr692-observed-event`), `styles/default.json`.

## Columns

24 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `value`, `AREA_M2`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`. EMS publishes no meaning for `AREA_M2`.

| Column | Most rows here |
|---|---|
| `source_layer` | `waterDepthA` (90,599), `observedEventA` (32,030), `maximumWaterExtentA` (20,537), `waterExtentA` (15,263) |
| `product_type` | `DEL` (158,449) |
| `event_type` | `<null>` (126,399), `5-Flood` (32,050) |
| `obj_desc` | `Water Depth` (90,599), `Riverine flood` (32,050), `Maximum Water Extent` (20,537), `Water Extent` (15,263) |
| `notation` | `<null>` (90,599), `Not Applicable` (35,737), `Flood trace` (16,758), `Flooded area` (15,272) |
| `det_method` | `Semi-automatic extraction` (153,661), `Photo-interpretation` (2,502), `Automatic extraction` (2,286) |
| `dmg_src_name` | `Not Applicable` (126,399), `GeoEye-1` (12,656), `SPOT-6-7` (6,336), `Sentinel-1` (6,276) |
| `value` | `<null>` (67,850), `0.15 - 0.50` (35,566), `0.50 - 1.00` (29,884), `1.00 - 2.00` (17,067) |

## Provenance

From the EMS Rapid Mapping API record of EMSR692 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR692_AOI01_DEL_MONIT01_v3.zip`: AOI 01, Delineation, monitoring 1, version 3
- `EMSR692_AOI01_DEL_MONIT02_v4.zip`: AOI 01, Delineation, monitoring 2, version 4
- `EMSR692_AOI01_DEL_MONIT03_v3.zip`: AOI 01, Delineation, monitoring 3, version 3
- `EMSR692_AOI02_DEL_MONIT01_v3.zip`: AOI 02, Delineation, monitoring 1, version 3
- `EMSR692_AOI02_DEL_MONIT02_v2.zip`: AOI 02, Delineation, monitoring 2, version 2
- `EMSR692_AOI02_DEL_MONIT03_v3.zip`: AOI 02, Delineation, monitoring 3, version 3
- `EMSR692_AOI02_DEL_MONIT04_v2.zip`: AOI 02, Delineation, monitoring 4, version 2
- `EMSR692_AOI02_DEL_MONIT05_v2.zip`: AOI 02, Delineation, monitoring 5, version 2
- `EMSR692_AOI02_DEL_PRODUCT_v2.zip`: AOI 02, Delineation, first product, version 2
- `EMSR692_AOI03_DEL_MONIT01_v3.zip`: AOI 03, Delineation, monitoring 1, version 3
- `EMSR692_AOI03_DEL_MONIT02_v2.zip`: AOI 03, Delineation, monitoring 2, version 2
- `EMSR692_AOI03_DEL_MONIT03_v2.zip`: AOI 03, Delineation, monitoring 3, version 2
- `EMSR692_AOI03_DEL_MONIT04_v2.zip`: AOI 03, Delineation, monitoring 4, version 2
- `EMSR692_AOI03_DEL_MONIT05_v2.zip`: AOI 03, Delineation, monitoring 5, version 2
- `EMSR692_AOI03_DEL_PRODUCT_v3.zip`: AOI 03, Delineation, first product, version 3
- `EMSR692_AOI04_DEL_MONIT01_v3.zip`: AOI 04, Delineation, monitoring 1, version 3
- `EMSR692_AOI04_DEL_MONIT02_v2.zip`: AOI 04, Delineation, monitoring 2, version 2
- `EMSR692_AOI04_DEL_MONIT03_v3.zip`: AOI 04, Delineation, monitoring 3, version 3
- `EMSR692_AOI04_DEL_MONIT04_v2.zip`: AOI 04, Delineation, monitoring 4, version 2
- `EMSR692_AOI04_DEL_PRODUCT_v2.zip`: AOI 04, Delineation, first product, version 2
- `EMSR692_AOI05_DEL_MONIT01_v2.zip`: AOI 05, Delineation, monitoring 1, version 2
- `EMSR692_AOI05_DEL_MONIT02_v3.zip`: AOI 05, Delineation, monitoring 2, version 3
- `EMSR692_AOI05_DEL_MONIT03_v3.zip`: AOI 05, Delineation, monitoring 3, version 3
- `EMSR692_AOI05_DEL_MONIT04_v2.zip`: AOI 05, Delineation, monitoring 4, version 2
- `EMSR692_AOI05_DEL_MONIT05_v2.zip`: AOI 05, Delineation, monitoring 5, version 2
- `EMSR692_AOI05_DEL_PRODUCT_v2.zip`: AOI 05, Delineation, first product, version 2
- `EMSR692_AOI06_DEL_MONIT01_v3.zip`: AOI 06, Delineation, monitoring 1, version 3
- `EMSR692_AOI07_DEL_MONIT01_v2.zip`: AOI 07, Delineation, monitoring 1, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr692/emsr692-observed-event/collection.json).
