# EMSR747 Wildfire in Central Macedonia region, Greece: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`) of the Copernicus EMS Rapid Mapping activation [EMSR747](https://mapping.emergency.copernicus.eu/activations/EMSR747/), Wildfire in Central Macedonia region, Greece (Wildfire, Greece): 237 features from 2 product package(s), AOI 01 Serres. Rows by `notation`: Burnt area (228), Active Flames (9). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR747. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR747] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr747-observed-event.parquet` (GeoParquet), `emsr747-observed-event.pmtiles` (tiles, layer `emsr747-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (228), `observedEventP` (9) |
| `product_type` | `DEL` (237) |
| `event_type` | `8-Wildfire` (237) |
| `obj_desc` | `Forest Fire` (237) |
| `notation` | `Burnt area` (228), `Active Flames` (9) |
| `det_method` | `Semi-automatic extraction` (228), `Photo-interpretation` (9) |
| `dmg_src_name` | `Pleiades-1A-1B` (123), `GeoEye-1` (114) |

## Provenance

From the EMS Rapid Mapping API record of EMSR747 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR747_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR747_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr747/emsr747-observed-event/collection.json).
