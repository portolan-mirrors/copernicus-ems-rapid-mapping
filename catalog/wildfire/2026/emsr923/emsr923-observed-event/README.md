# EMSR923 Wildfire In Skyros, Greece: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`) of the Copernicus EMS Rapid Mapping activation [EMSR923](https://mapping.emergency.copernicus.eu/activations/EMSR923/), Wildfire In Skyros, Greece (Wildfire, Greece): 317 features from 3 product package(s), AOI 01 Atsitsa. Rows by `notation`: Burnt area (294), Active Flames (23). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR923. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR923] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr923-observed-event.parquet` (GeoParquet), `emsr923-observed-event.pmtiles` (tiles, layer `emsr923-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (294), `observedEventP` (23) |
| `product_type` | `DEL` (317) |
| `event_type` | `8-Wildfire` (317) |
| `obj_desc` | `Forest Fire` (317) |
| `notation` | `Burnt area` (294), `Active Flames` (23) |
| `det_method` | `Semi-automatic extraction` (294), `Photo-interpretation` (23) |
| `dmg_src_name` | `Legion` (213), `SPOT-6-7` (104) |

## Provenance

From the EMS Rapid Mapping API record of EMSR923 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR923_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR923_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR923_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr923/emsr923-observed-event/collection.json).
