# EMSR908 Wildfires in Castilla y Leon, Spain and Norte, Portugal: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR908](https://mapping.emergency.copernicus.eu/activations/EMSR908/), Wildfires in Castilla y Leon, Spain and Norte, Portugal (Wildfire, Spain, Portugal): 1,128 features from 2 product package(s), AOI 01 Fermoselle. Rows by `notation`: Burnt area (1,125), Active Flames (2), Fire Fronts (1). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR908. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR908] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr908-observed-event.parquet` (GeoParquet), `emsr908-observed-event.pmtiles` (tiles, layer `emsr908-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (1,125), `observedEventP` (2), `observedEventL` (1) |
| `product_type` | `GRA` (1,124), `FEP` (4) |
| `event_type` | `8-Wildfire` (1,128) |
| `obj_desc` | `Land fire: Brush, bush, Pasture` (1,128) |
| `notation` | `Burnt area` (1,125), `Active Flames` (2), `Fire Fronts` (1) |
| `det_method` | `Semi-automatic extraction` (1,125), `Photo-interpretation` (3) |
| `dmg_src_name` | `SPOT-6-7` (1,124), `Sentinel-2` (4) |

## Provenance

From the EMS Rapid Mapping API record of EMSR908 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR908_AOI01_FEP_PRODUCT_v2.zip`: AOI 01, First Estimate, first product, version 2
- `EMSR908_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr908/emsr908-observed-event/collection.json).
