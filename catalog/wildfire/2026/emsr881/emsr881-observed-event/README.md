# EMSR881 Forest fire in Huelva, Spain: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`) of the Copernicus EMS Rapid Mapping activation [EMSR881](https://mapping.emergency.copernicus.eu/activations/EMSR881/), Forest fire in Huelva, Spain (Wildfire, Spain): 544 features from 3 product package(s), AOI 01 Gibraleon. Rows by `notation`: Burnt area (526), Active Flames (18). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR881. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR881] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr881-observed-event.parquet` (GeoParquet), `emsr881-observed-event.pmtiles` (tiles, layer `emsr881-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (526), `observedEventP` (18) |
| `product_type` | `GRA` (437), `DEL` (91), `FEP` (16) |
| `event_type` | `8-Wildfire` (544) |
| `obj_desc` | `Forest Fire` (544) |
| `notation` | `Burnt area` (526), `Active Flames` (18) |
| `det_method` | `Semi-automatic extraction` (526), `Photo-interpretation` (18) |
| `dmg_src_name` | `Legion` (437), `Sentinel-2` (107) |

## Provenance

From the EMS Rapid Mapping API record of EMSR881 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR881_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR881_AOI01_FEP_PRODUCT_v1.zip`: AOI 01, First Estimate, first product, version 1
- `EMSR881_AOI01_GRA_PRODUCT_v2.zip`: AOI 01, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr881/emsr881-observed-event/collection.json).
