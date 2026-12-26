# EMSR873 Wildfire in Tuscany, Italy: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`) of the Copernicus EMS Rapid Mapping activation [EMSR873](https://mapping.emergency.copernicus.eu/activations/EMSR873/), Wildfire in Tuscany, Italy (Wildfire, Italy): 910 features from 2 product package(s), AOI 01 Pisa. Rows by `notation`: Burnt area (897), Active Flames (13). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR873. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR873] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr873-observed-event.parquet` (GeoParquet), `emsr873-observed-event.pmtiles` (tiles, layer `emsr873-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (897), `observedEventP` (13) |
| `product_type` | `GRA` (575), `DEL` (335) |
| `event_type` | `8-Wildfire` (910) |
| `obj_desc` | `Forest Fire` (910) |
| `notation` | `Burnt area` (897), `Active Flames` (13) |
| `det_method` | `Semi-automatic extraction` (897), `Photo-interpretation` (13) |
| `dmg_src_name` | `SPOT-6-7` (575), `Legion` (335) |

## Provenance

From the EMS Rapid Mapping API record of EMSR873 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR873_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR873_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr873/emsr873-observed-event/collection.json).
