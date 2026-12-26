# EMSR875 Wildfire in Bavaria, Germany: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`) of the Copernicus EMS Rapid Mapping activation [EMSR875](https://mapping.emergency.copernicus.eu/activations/EMSR875/), Wildfire in Bavaria, Germany (Wildfire, Germany): 54 features from 2 product package(s), AOI 01 Sauruesselkopf. Rows by `notation`: Burnt area (52), Active Flames (2). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR875. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR875] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr875-observed-event.parquet` (GeoParquet), `emsr875-observed-event.pmtiles` (tiles, layer `emsr875-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (52), `observedEventP` (2) |
| `product_type` | `DEL` (33), `GRA` (21) |
| `event_type` | `8-Wildfire` (54) |
| `obj_desc` | `Forest Fire` (54) |
| `notation` | `Burnt area` (52), `Active Flames` (2) |
| `det_method` | `Photo-interpretation` (54) |
| `dmg_src_name` | `PlanetScope` (33), `Legion` (21) |

## Provenance

From the EMS Rapid Mapping API record of EMSR875 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR875_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR875_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr875/emsr875-observed-event/collection.json).
