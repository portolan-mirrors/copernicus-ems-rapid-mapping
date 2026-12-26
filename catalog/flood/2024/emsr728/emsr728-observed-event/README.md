# EMSR728 Flood in Germany: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `maximumFloodExtentA`, `observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR728](https://mapping.emergency.copernicus.eu/activations/EMSR728/), Flood in Germany (Flood, Germany): 100,135 features from 24 product package(s), AOI 01 Stuttgart, 03 Regensburg, 04 Donauwoerth, 05 Landshut, 06 Landsberg am Lech, 07 Weiden in der Oberpfalz, 08 Cham, 09 Bogen. Rows by `source_layer`: floodDepthA (85,586), maximumFloodExtentA (8,049), observedEventA (6,500). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR728. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR728] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr728-observed-event.parquet` (GeoParquet), `emsr728-observed-event.pmtiles` (tiles, layer `emsr728-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (85,586), `maximumFloodExtentA` (8,049), `observedEventA` (6,500) |
| `product_type` | `DEL` (100,052), `GRA` (83) |
| `event_type` | `<null>` (85,586), `5-Flood` (14,549) |
| `obj_desc` | `Estimated Flood Depth` (85,586), `Riverine flood` (14,549) |
| `notation` | `<null>` (85,586), `Maximum flood extent` (8,049), `Flooded area` (6,092), `Flood trace` (408) |
| `det_method` | `Semi-automatic extraction` (99,299), `Photo-interpretation` (836) |
| `dmg_src_name` | `Not Applicable` (93,635), `COSMO-SkyMed Second Generation` (2,237), `Sentinel-2` (1,150), `Sentinel-1` (925) |
| `value` | `0.50 - 1.00` (37,774), `1.00 - 2.00` (21,335), `Below 0.50` (21,270), `<null>` (14,549) |

## Provenance

From the EMS Rapid Mapping API record of EMSR728 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR728_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR728_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR728_AOI01_DEL_PRODUCT_v2.zip`: AOI 01, Delineation, first product, version 2
- `EMSR728_AOI03_DEL_MONIT01_v2.zip`: AOI 03, Delineation, monitoring 1, version 2
- `EMSR728_AOI03_DEL_MONIT02_v2.zip`: AOI 03, Delineation, monitoring 2, version 2
- `EMSR728_AOI03_DEL_MONIT03_v2.zip`: AOI 03, Delineation, monitoring 3, version 2
- `EMSR728_AOI03_DEL_MONIT04_v3.zip`: AOI 03, Delineation, monitoring 4, version 3
- `EMSR728_AOI03_DEL_MONIT05_v1.zip`: AOI 03, Delineation, monitoring 5, version 1
- `EMSR728_AOI03_DEL_MONIT06_v1.zip`: AOI 03, Delineation, monitoring 6, version 1
- `EMSR728_AOI04_DEL_MONIT01_v1.zip`: AOI 04, Delineation, monitoring 1, version 1
- `EMSR728_AOI04_DEL_MONIT02_v1.zip`: AOI 04, Delineation, monitoring 2, version 1
- `EMSR728_AOI04_DEL_MONIT03_v1.zip`: AOI 04, Delineation, monitoring 3, version 1
- `EMSR728_AOI04_DEL_MONIT04_v1.zip`: AOI 04, Delineation, monitoring 4, version 1
- `EMSR728_AOI04_DEL_PRODUCT_v2.zip`: AOI 04, Delineation, first product, version 2
- `EMSR728_AOI05_DEL_MONIT01_v1.zip`: AOI 05, Delineation, monitoring 1, version 1
- `EMSR728_AOI05_DEL_PRODUCT_v2.zip`: AOI 05, Delineation, first product, version 2
- `EMSR728_AOI06_DEL_MONIT01_v1.zip`: AOI 06, Delineation, monitoring 1, version 1
- `EMSR728_AOI06_DEL_PRODUCT_v2.zip`: AOI 06, Delineation, first product, version 2
- `EMSR728_AOI07_DEL_MONIT01_v1.zip`: AOI 07, Delineation, monitoring 1, version 1
- `EMSR728_AOI07_DEL_MONIT02_v2.zip`: AOI 07, Delineation, monitoring 2, version 2
- `EMSR728_AOI07_DEL_MONIT03_v2.zip`: AOI 07, Delineation, monitoring 3, version 2
- `EMSR728_AOI08_DEL_MONIT01_v1.zip`: AOI 08, Delineation, monitoring 1, version 1
- `EMSR728_AOI08_DEL_PRODUCT_v2.zip`: AOI 08, Delineation, first product, version 2
- `EMSR728_AOI09_GRA_PRODUCT_v1.zip`: AOI 09, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr728/emsr728-observed-event/collection.json).
