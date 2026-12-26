# EMSR849 Storm Claudia in Ireland: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `observedEventA`, `modelledEventA`, `maximumFloodExtentA`) of the Copernicus EMS Rapid Mapping activation [EMSR849](https://mapping.emergency.copernicus.eu/activations/EMSR849/), Storm Claudia in Ireland (Storm, Ireland): 53,062 features from 15 product package(s), AOI 01 Athlone, 02 Mountmellick, 03 Durrow, 04 Tipperary. Rows by `source_layer`: floodDepthA (34,502), observedEventA (7,523), modelledEventA (6,379), and 1 more values (4,658 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR849. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR849] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr849-observed-event.parquet` (GeoParquet), `emsr849-observed-event.pmtiles` (tiles, layer `emsr849-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (34,502), `observedEventA` (7,523), `modelledEventA` (6,379), `maximumFloodExtentA` (4,658) |
| `product_type` | `DEL` (53,062) |
| `event_type` | `<null>` (34,502), `5-Flood` (18,560) |
| `obj_desc` | `Estimated Flood Depth` (34,502), `Riverine flood` (18,016), `Flash flood` (337), `Riverine Flood` (207) |
| `notation` | `<null>` (34,502), `Flooded area` (13,695), `Maximum flood extent` (4,658), `Flooded Area` (207) |
| `det_method` | `Modelling` (45,539), `Semi-automatic extraction` (7,523) |
| `dmg_src_name` | `Not Applicable` (45,539), `Sentinel-1` (3,955), `ICEYE` (3,568) |
| `value` | `<null>` (18,560), `Below 0.50` (13,633), `2.00 to 4.00` (7,282), `0.50 to 1.00` (6,441) |

## Provenance

From the EMS Rapid Mapping API record of EMSR849 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR849_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR849_AOI01_DEL_MONIT02_v2.zip`: AOI 01, Delineation, monitoring 2, version 2
- `EMSR849_AOI01_DEL_PRODUCT_v2.zip`: AOI 01, Delineation, first product, version 2
- `EMSR849_AOI02_DEL_MONIT01_v1.zip`: AOI 02, Delineation, monitoring 1, version 1
- `EMSR849_AOI02_DEL_MONIT02_v1.zip`: AOI 02, Delineation, monitoring 2, version 1
- `EMSR849_AOI02_DEL_MONIT03_v1.zip`: AOI 02, Delineation, monitoring 3, version 1
- `EMSR849_AOI02_DEL_PRODUCT_v1.zip`: AOI 02, Delineation, first product, version 1
- `EMSR849_AOI03_DEL_MONIT01_v1.zip`: AOI 03, Delineation, monitoring 1, version 1
- `EMSR849_AOI03_DEL_MONIT02_v1.zip`: AOI 03, Delineation, monitoring 2, version 1
- `EMSR849_AOI03_DEL_MONIT03_v1.zip`: AOI 03, Delineation, monitoring 3, version 1
- `EMSR849_AOI03_DEL_PRODUCT_v1.zip`: AOI 03, Delineation, first product, version 1
- `EMSR849_AOI04_DEL_MONIT01_v1.zip`: AOI 04, Delineation, monitoring 1, version 1
- `EMSR849_AOI04_DEL_MONIT02_v1.zip`: AOI 04, Delineation, monitoring 2, version 1
- `EMSR849_AOI04_DEL_MONIT03_v1.zip`: AOI 04, Delineation, monitoring 3, version 1
- `EMSR849_AOI04_DEL_PRODUCT_v1.zip`: AOI 04, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2025/emsr849/emsr849-observed-event/collection.json).
