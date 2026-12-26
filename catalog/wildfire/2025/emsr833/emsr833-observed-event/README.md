# EMSR833 Wildfires in Western Greece region, Greece: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR833](https://mapping.emergency.copernicus.eu/activations/EMSR833/), Wildfires in Western Greece region, Greece (Wildfire, Greece): 598 features from 2 product package(s), AOI 01 Agios Stefanos, 02 Sichaina. Rows by `notation`: Burnt area (598). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR833. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR833] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr833-observed-event.parquet` (GeoParquet), `emsr833-observed-event.pmtiles` (tiles, layer `emsr833-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (598) |
| `product_type` | `DEL` (598) |
| `event_type` | `8-Wildfire` (598) |
| `obj_desc` | `Forest Fire` (598) |
| `notation` | `Burnt area` (598) |
| `det_method` | `Semi-automatic extraction` (598) |
| `dmg_src_name` | `WorldView-2` (465), `SPOT-6-7` (133) |

## Provenance

From the EMS Rapid Mapping API record of EMSR833 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR833_AOI01_DEL_PRODUCT_v2.zip`: AOI 01, Delineation, first product, version 2
- `EMSR833_AOI02_DEL_PRODUCT_v1.zip`: AOI 02, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr833/emsr833-observed-event/collection.json).
