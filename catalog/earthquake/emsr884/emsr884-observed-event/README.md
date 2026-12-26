# EMSR884 Earthquake in Venezuela: observed event (hazard extent)

The observed event (hazard extent) layers (`groundMovementA`) of the Copernicus EMS Rapid Mapping activation [EMSR884](https://mapping.emergency.copernicus.eu/activations/EMSR884/), Earthquake in Venezuela (Earthquake, Venezuela; event 2026-06-24, activated 2026-06-25): 615 features from 1 product package(s), AOI 00 Central Coastal Venezuela. Rows by `source_layer`: groundMovementA (615). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR884. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR884] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr884-observed-event.parquet` (GeoParquet), `emsr884-observed-event.pmtiles` (tiles, layer `emsr884-observed-event`), `styles/default.json`.

## Columns

21 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `groundMovementA` (615) |
| `product_type` | `GRM` (615) |
| `obj_desc` | `LOS Displacement` (615) |
| `det_method` | `Automatic extraction` (615) |
| `dmg_src_name` | `Not Applicable` (615) |
| `value` | `0.05 to 0.1` (189), `0.1 to 0.2` (131), `0 to 0.05` (105), `-0.05 to 0` (86) |

## Provenance

From the EMS Rapid Mapping API record of EMSR884 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr884/emsr884-observed-event/collection.json).
