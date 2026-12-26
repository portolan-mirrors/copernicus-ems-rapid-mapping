# EMSR935 Flood in Alicante-Valencia Regions, Spain: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `floodDepthA`, `modelledEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR935](https://mapping.emergency.copernicus.eu/activations/EMSR935/), Flood in Alicante-Valencia Regions, Spain (Flood, Spain): 2,536 features from 2 product package(s), AOI 01 Moraira, 02 Gandia. Rows by `notation`: null on 524; Flooded area (1,947), Flood trace (65). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR935. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR935] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr935-observed-event.parquet` (GeoParquet), `emsr935-observed-event.pmtiles` (tiles, layer `emsr935-observed-event`), `styles/default.json`.

## Columns

24 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (1,678), `floodDepthA` (524), `modelledEventA` (334) |
| `product_type` | `GRA` (1,676), `DEL` (860) |
| `event_type` | `5-Flood` (2,012), `<null>` (524) |
| `obj_desc` | `Riverine flood` (2,012), `Estimated Flood Depth` (524) |
| `notation` | `Flooded area` (1,947), `<null>` (524), `Flood trace` (65) |
| `det_method` | `Semi-automatic extraction` (1,677), `Modelling` (858), `Photo-interpretation` (1) |
| `dmg_src_name` | `GeoEye-1` (1,642), `Not Applicable` (858), `SPOT-6-7` (36) |
| `value` | `<null>` (2,012), `Below 0.50` (238), `0.50 to 1.00` (226), `1.00 to 2.00` (55) |

## Provenance

From the EMS Rapid Mapping API record of EMSR935 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR935_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR935_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr935/emsr935-observed-event/collection.json).
