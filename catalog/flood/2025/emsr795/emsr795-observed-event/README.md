# EMSR795 Flood in Italy: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR795](https://mapping.emergency.copernicus.eu/activations/EMSR795/), Flood in Italy (Flood, Italy): 1,671 features from 3 product package(s), AOI 02 Sesto Fiorentino, 06 Montelupo. Rows by `source_layer`: floodDepthA (1,111), observedEventA (560). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR795. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR795] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr795-observed-event.parquet` (GeoParquet), `emsr795-observed-event.pmtiles` (tiles, layer `emsr795-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (1,111), `observedEventA` (560) |
| `product_type` | `DEL` (1,425), `GRA` (246) |
| `event_type` | `<null>` (1,111), `5-Flood` (560) |
| `obj_desc` | `Estimated Flood Depth` (1,111), `Riverine flood` (560) |
| `notation` | `<null>` (1,111), `Flooded area` (551), `Flood trace` (9) |
| `det_method` | `Semi-automatic extraction` (1,662), `Photo-interpretation` (9) |
| `dmg_src_name` | `Not Applicable` (1,111), `Sentinel-1` (314), `Pleiades-1A-1B` (246) |
| `value` | `<null>` (560), `Below 0.50` (441), `0.50 - 1.00` (441), `1.00 - 2.00` (197) |

## Provenance

From the EMS Rapid Mapping API record of EMSR795 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR795_AOI02_DEL_PRODUCT_v2.zip`: AOI 02, Delineation, first product, version 2
- `EMSR795_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR795_AOI06_DEL_PRODUCT_v2.zip`: AOI 06, Delineation, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr795/emsr795-observed-event/collection.json).
