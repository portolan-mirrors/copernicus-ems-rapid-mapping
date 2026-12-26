# EMSR897 Wildfire in Tintwistle, United Kingdom: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `previousObservedEventA`, `observedEventP`) of the Copernicus EMS Rapid Mapping activation [EMSR897](https://mapping.emergency.copernicus.eu/activations/EMSR897/), Wildfire in Tintwistle, United Kingdom (Wildfire, United Kingdom): 54 features from 2 product package(s), AOI 01 Tintwistle Moor. Rows by `notation`: Burnt area (37), Previous burnt area (12), Active Flames (5). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR897. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR897] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr897-observed-event.parquet` (GeoParquet), `emsr897-observed-event.pmtiles` (tiles, layer `emsr897-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (37), `previousObservedEventA` (12), `observedEventP` (5) |
| `product_type` | `DEL` (40), `FEP` (14) |
| `event_type` | `8-Wildfire` (54) |
| `obj_desc` | `Land fire: Brush, bush, Pasture` (54) |
| `notation` | `Burnt area` (37), `Previous burnt area` (12), `Active Flames` (5) |
| `det_method` | `Semi-automatic extraction` (49), `Photo-interpretation` (5) |
| `dmg_src_name` | `WorldView-3` (30), `Sentinel-2` (24) |

## Provenance

From the EMS Rapid Mapping API record of EMSR897 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR897_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR897_AOI01_FEP_PRODUCT_v2.zip`: AOI 01, First Estimate, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr897/emsr897-observed-event/collection.json).
