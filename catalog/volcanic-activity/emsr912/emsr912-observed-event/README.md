# EMSR912 Volcano eruption in Guatemala: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR912](https://mapping.emergency.copernicus.eu/activations/EMSR912/), Volcano eruption in Guatemala (Volcanic activity, Guatemala): 8 features from 2 product package(s), AOI 01 El Fuego. Rows by `notation`: Not Applicable (7), Deposit (1). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR912. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR912] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr912-observed-event.parquet` (GeoParquet), `emsr912-observed-event.pmtiles` (tiles, layer `emsr912-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (8) |
| `product_type` | `DEL` (8) |
| `event_type` | `2-Volcanic Activity` (8) |
| `obj_desc` | `Pyroclastic flow` (7), `Ash fall` (1) |
| `notation` | `Not Applicable` (7), `Deposit` (1) |
| `det_method` | `Photo-interpretation` (7), `Semi-automatic extraction` (1) |
| `dmg_src_name` | `COSMO-SkyMed Second Generation` (5), `Legion` (3) |

## Provenance

From the EMS Rapid Mapping API record of EMSR912 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

- `EMSR912_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR912_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/volcanic-activity/emsr912/emsr912-observed-event/collection.json).
