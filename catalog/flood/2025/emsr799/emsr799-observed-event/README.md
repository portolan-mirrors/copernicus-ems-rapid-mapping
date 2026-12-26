# EMSR799 Flood in Bolivia: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR799](https://mapping.emergency.copernicus.eu/activations/EMSR799/), Flood in Bolivia (Flood, Bolivia): 8,625 features from 7 product package(s), AOI 02 Rio Desaguadero, 03 Rio Mamore, 04 Toledo. Rows by `source_layer`: floodDepthA (4,959), observedEventA (3,666). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR799. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR799] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr799-observed-event.parquet` (GeoParquet), `emsr799-observed-event.pmtiles` (tiles, layer `emsr799-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `value`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (4,959), `observedEventA` (3,666) |
| `product_type` | `DEL` (7,110), `FEP` (766), `GRA` (749) |
| `event_type` | `<null>` (4,959), `5-Flood` (3,666) |
| `obj_desc` | `Estimated Flood Depth` (4,959), `Riverine flood` (3,666) |
| `notation` | `<null>` (4,959), `Flooded area` (3,632), `Flood trace` (34) |
| `det_method` | `Semi-automatic extraction` (7,842), `Photo-interpretation` (783) |
| `dmg_src_name` | `Not Applicable` (4,959), `Sentinel-2` (1,719), `Sentinel-1` (766), `Pleiades-1A-1B` (749) |
| `value` | `<null>` (3,666), `Below 0.50` (2,727), `0.50 - 1.00` (976), `1.00 - 2.00` (574) |

## Provenance

From the EMS Rapid Mapping API record of EMSR799 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR799_AOI02_DEL_PRODUCT_v1.zip`: AOI 02, Delineation, first product, version 1
- `EMSR799_AOI02_FEP_PRODUCT_v1.zip`: AOI 02, First Estimate, first product, version 1
- `EMSR799_AOI03_DEL_PRODUCT_v1.zip`: AOI 03, Delineation, first product, version 1
- `EMSR799_AOI03_FEP_PRODUCT_v1.zip`: AOI 03, First Estimate, first product, version 1
- `EMSR799_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR799_AOI04_DEL_PRODUCT_v1.zip`: AOI 04, Delineation, first product, version 1
- `EMSR799_AOI04_FEP_PRODUCT_v1.zip`: AOI 04, First Estimate, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr799/emsr799-observed-event/collection.json).
