# EMSR870 Flood in Ecuador: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `observedEventA`, `modelledEventA`, `maximumFloodExtentA`) of the Copernicus EMS Rapid Mapping activation [EMSR870](https://mapping.emergency.copernicus.eu/activations/EMSR870/), Flood in Ecuador (Flood, Ecuador): 3,989 features from 7 product package(s), AOI 05 La Selva, 08 Montalvo, 10 Pedro Carbo, 13 Babahoyo. Rows by `notation`: null on 1,441; Flooded area (2,006), Maximum flood extent (542). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR870. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR870] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr870-observed-event.parquet` (GeoParquet), `emsr870-observed-event.pmtiles` (tiles, layer `emsr870-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (1,441), `observedEventA` (1,153), `modelledEventA` (853), `maximumFloodExtentA` (542) |
| `product_type` | `DEL` (3,428), `GRA` (561) |
| `event_type` | `5-Flood` (2,548), `<null>` (1,441) |
| `obj_desc` | `Riverine flood` (2,456), `Estimated Flood Depth` (1,441), `Flash flood` (92) |
| `notation` | `Flooded area` (2,006), `<null>` (1,441), `Maximum flood extent` (542) |
| `det_method` | `Modelling` (2,836), `Semi-automatic extraction` (1,153) |
| `dmg_src_name` | `Not Applicable` (2,836), `Sentinel-1` (592), `Legion` (561) |
| `value` | `<null>` (2,548), `Below 0.50` (1,082), `0.50 to 1.00` (272), `1.00 to 2.00` (68) |

## Provenance

From the EMS Rapid Mapping API record of EMSR870 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR870_AOI05_DEL_MONIT01_v1.zip`: AOI 05, Delineation, monitoring 1, version 1
- `EMSR870_AOI05_DEL_PRODUCT_v1.zip`: AOI 05, Delineation, first product, version 1
- `EMSR870_AOI08_DEL_MONIT01_v1.zip`: AOI 08, Delineation, monitoring 1, version 1
- `EMSR870_AOI08_DEL_PRODUCT_v2.zip`: AOI 08, Delineation, first product, version 2
- `EMSR870_AOI10_DEL_MONIT01_v1.zip`: AOI 10, Delineation, monitoring 1, version 1
- `EMSR870_AOI10_DEL_PRODUCT_v1.zip`: AOI 10, Delineation, first product, version 1
- `EMSR870_AOI13_GRA_PRODUCT_v1.zip`: AOI 13, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr870/emsr870-observed-event/collection.json).
