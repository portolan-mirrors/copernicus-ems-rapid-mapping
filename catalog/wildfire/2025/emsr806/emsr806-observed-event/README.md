# EMSR806 Wildfires on Chios Island Greece: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR806](https://mapping.emergency.copernicus.eu/activations/EMSR806/), Wildfires on Chios Island Greece (Wildfire, Greece): 1,318 features from 6 product package(s), AOI 01 Chios, 02 Leptopoda. Rows by `notation`: Burnt area (1,234), Active Flames (65), Fire Fronts (19). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR806. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR806] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr806-observed-event.parquet` (GeoParquet), `emsr806-observed-event.pmtiles` (tiles, layer `emsr806-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (1,234), `observedEventP` (65), `observedEventL` (19) |
| `product_type` | `DEL` (1,316), `FEP` (2) |
| `event_type` | `8-Wildfire` (1,318) |
| `obj_desc` | `Forest Fire` (1,318) |
| `notation` | `Burnt area` (1,234), `Active Flames` (65), `Fire Fronts` (19) |
| `det_method` | `Semi-automatic extraction` (1,232), `Photo-interpretation` (86) |
| `dmg_src_name` | `SPOT-6-7` (651), `Pleiades-1A-1B` (637), `Legion` (20), `Sentinel-2` (10) |

## Provenance

From the EMS Rapid Mapping API record of EMSR806 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR806_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR806_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR806_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR806_AOI01_FEP_PRODUCT_v1.zip`: AOI 01, First Estimate, first product, version 1
- `EMSR806_AOI02_DEL_MONIT01_v1.zip`: AOI 02, Delineation, monitoring 1, version 1
- `EMSR806_AOI02_DEL_PRODUCT_v1.zip`: AOI 02, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr806/emsr806-observed-event/collection.json).
