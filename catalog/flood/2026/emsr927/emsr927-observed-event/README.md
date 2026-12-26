# EMSR927 Flood in Nepal: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR927](https://mapping.emergency.copernicus.eu/activations/EMSR927/), Flood in Nepal (Flood, Nepal): 60 features from 6 product package(s), AOI 01 Syapru Besi, 02 Timure, 03 Bidur, 05 Phosretar. Rows by `notation`: Not Applicable (60). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR927. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR927] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr927-observed-event.parquet` (GeoParquet), `emsr927-observed-event.pmtiles` (tiles, layer `emsr927-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (60) |
| `product_type` | `GRA` (60) |
| `event_type` | `6-Mass Movement` (60) |
| `obj_desc` | `Landslide` (60) |
| `notation` | `Not Applicable` (60) |
| `det_method` | `Photo-interpretation` (60) |
| `dmg_src_name` | `Pleiades Neo` (37), `Legion` (9), `Pleiades-1A-1B` (6), `RESURSP` (5) |

## Provenance

From the EMS Rapid Mapping API record of EMSR927 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR927_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR927_AOI02_GRA_PRODUCT_v2.zip`: AOI 02, Grading, first product, version 2
- `EMSR927_AOI03_GRA_MONIT01_v1.zip`: AOI 03, Grading, monitoring 1, version 1
- `EMSR927_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR927_AOI05_GRA_MONIT01_v2.zip`: AOI 05, Grading, monitoring 1, version 2
- `EMSR927_AOI05_GRA_PRODUCT_v3.zip`: AOI 05, Grading, first product, version 3

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr927/emsr927-observed-event/collection.json).
