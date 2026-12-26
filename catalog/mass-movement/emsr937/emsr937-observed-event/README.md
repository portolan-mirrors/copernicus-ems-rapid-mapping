# EMSR937 Mass Movement in Manteigas, Portugal: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR937](https://mapping.emergency.copernicus.eu/activations/EMSR937/), Mass Movement in Manteigas, Portugal (Mass movement, Portugal; event 2026-11-18, activated 2026-11-20): 10 features from 1 product package(s), AOI 01 Manteigas. Rows by `notation`: Not Applicable (7), Flood trace (3). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR937. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR937] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr937-observed-event.parquet` (GeoParquet), `emsr937-observed-event.pmtiles` (tiles, layer `emsr937-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (10) |
| `product_type` | `GRA` (10) |
| `event_type` | `6-Mass Movement` (7), `5-Flood` (3) |
| `obj_desc` | `Mudflow` (7), `Flash flood` (3) |
| `notation` | `Not Applicable` (7), `Flood trace` (3) |
| `det_method` | `Photo-interpretation` (10) |
| `dmg_src_name` | `Pleiades Neo` (10) |

## Provenance

From the EMS Rapid Mapping API record of EMSR937 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/mass-movement/emsr937/emsr937-observed-event/collection.json).
