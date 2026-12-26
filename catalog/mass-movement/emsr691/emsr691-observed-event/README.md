# EMSR691 Landslide in western Slovenia: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR691](https://mapping.emergency.copernicus.eu/activations/EMSR691/), Landslide in western Slovenia (Mass movement, Slovenia): 135 features from 2 product package(s), AOI 01 Pasja Ravan. Rows by `notation`: Not Applicable (135). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR691. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR691] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr691-observed-event.parquet` (GeoParquet), `emsr691-observed-event.pmtiles` (tiles, layer `emsr691-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (135) |
| `product_type` | `GRA` (135) |
| `event_type` | `6-Mass Movement` (135) |
| `obj_desc` | `Landslide` (135) |
| `notation` | `Not Applicable` (135) |
| `det_method` | `Photo-interpretation` (135) |
| `dmg_src_name` | `Drone Imagery` (107), `Pleiades-1A-1B` (28) |

## Provenance

From the EMS Rapid Mapping API record of EMSR691 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

- `EMSR691_AOI01_GRA_MONIT01_v1.zip`: AOI 01, Grading, monitoring 1, version 1
- `EMSR691_AOI01_GRA_PRODUCT_v2.zip`: AOI 01, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/mass-movement/emsr691/emsr691-observed-event/collection.json).
