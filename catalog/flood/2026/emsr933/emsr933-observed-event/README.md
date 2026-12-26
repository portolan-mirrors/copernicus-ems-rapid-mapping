# EMSR933 Flood in Crete, Greece: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `floodDepthA`, `modelledEventA`, `maximumFloodExtentA`) of the Copernicus EMS Rapid Mapping activation [EMSR933](https://mapping.emergency.copernicus.eu/activations/EMSR933/), Flood in Crete, Greece (Flood, Greece): 7,393 features from 7 product package(s), AOI 01 Kastelli, 03 Tzermiado, 04 Agios Ioannis, 06 Agios Nikolaos, 07 Omalos. Rows by `notation`: null on 281; Flood trace (6,211), Flooded area (888), Maximum flood extent (12), and 1 more values (1 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR933. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR933] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr933-observed-event.parquet` (GeoParquet), `emsr933-observed-event.pmtiles` (tiles, layer `emsr933-observed-event`), `styles/default.json`.

## Columns

24 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (6,983), `floodDepthA` (281), `modelledEventA` (117), `maximumFloodExtentA` (12) |
| `product_type` | `GRA` (6,160), `DEL` (1,233) |
| `event_type` | `5-Flood` (7,111), `<null>` (281), `6-Mass Movement` (1) |
| `obj_desc` | `Flash flood` (7,026), `Estimated Flood Depth` (281), `Riverine flood` (85), `Mudflow` (1) |
| `notation` | `Flood trace` (6,211), `Flooded area` (888), `<null>` (281), `Maximum flood extent` (12) |
| `det_method` | `Semi-automatic extraction` (6,934), `Modelling` (410), `Photo-interpretation` (49) |
| `dmg_src_name` | `Legion` (6,322), `GeoEye-1` (618), `Not Applicable` (410), `WorldView-3` (30) |
| `value` | `<null>` (7,112), `Below 0.50` (215), `0.50 to 1.00` (25), `1.00 to 2.00` (23) |

## Provenance

From the EMS Rapid Mapping API record of EMSR933 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR933_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR933_AOI03_DEL_MONIT02_v1.zip`: AOI 03, Delineation, monitoring 2, version 1
- `EMSR933_AOI03_DEL_PRODUCT_v1.zip`: AOI 03, Delineation, first product, version 1
- `EMSR933_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR933_AOI04_DEL_MONIT01_v1.zip`: AOI 04, Delineation, monitoring 1, version 1
- `EMSR933_AOI06_DEL_MONIT01_v1.zip`: AOI 06, Delineation, monitoring 1, version 1
- `EMSR933_AOI07_DEL_MONIT01_v1.zip`: AOI 07, Delineation, monitoring 1, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr933/emsr933-observed-event/collection.json).
