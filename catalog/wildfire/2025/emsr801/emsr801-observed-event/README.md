# EMSR801 Wildfire in Poland: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR801](https://mapping.emergency.copernicus.eu/activations/EMSR801/), Wildfire in Poland (Wildfire, Poland): 32 features from 3 product package(s), AOI 01 Biebrza National Park. Rows by `notation`: Burnt area (21), Active Flames (10), Fire Fronts (1). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR801. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR801] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr801-observed-event.parquet` (GeoParquet), `emsr801-observed-event.pmtiles` (tiles, layer `emsr801-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (21), `observedEventP` (10), `observedEventL` (1) |
| `product_type` | `DEL` (32) |
| `event_type` | `8-Wildfire` (32) |
| `obj_desc` | `Land fire: Brush, bush, Pasture` (32) |
| `notation` | `Burnt area` (21), `Active Flames` (10), `Fire Fronts` (1) |
| `det_method` | `Semi-automatic extraction` (27), `Photo-interpretation` (5) |
| `dmg_src_name` | `Pleiades Neo` (16), `WorldView-3` (14), `Sentinel-2` (2) |

## Provenance

From the EMS Rapid Mapping API record of EMSR801 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR801_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR801_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR801_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr801/emsr801-observed-event/collection.json).
