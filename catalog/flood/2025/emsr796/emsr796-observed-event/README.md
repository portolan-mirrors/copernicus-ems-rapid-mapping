# EMSR796 Flood In Ecuador: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `floodDepthA`, `maximumFloodExtentA`) of the Copernicus EMS Rapid Mapping activation [EMSR796](https://mapping.emergency.copernicus.eu/activations/EMSR796/), Flood In Ecuador (Flood, Ecuador): 6,359 features from 17 product package(s), AOI 01 Celica, 02 Portovelo, 03 San Roque, 04 Chaguarpamba, 05 Balsas, 06 Milagro, 07 Olmedo. Rows by `notation`: null on 289; Not Applicable (5,505), Flood trace (301), Flooded area (165), and 1 more values (99 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR796. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR796] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr796-observed-event.parquet` (GeoParquet), `emsr796-observed-event.pmtiles` (tiles, layer `emsr796-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `value`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (5,971), `floodDepthA` (289), `maximumFloodExtentA` (99) |
| `product_type` | `GRA` (5,442), `DEL` (917) |
| `event_type` | `6-Mass Movement` (5,505), `5-Flood` (565), `<null>` (289) |
| `obj_desc` | `Landslide` (5,465), `Estimated Flood Depth` (289), `Coastal flood` (263), `Flash flood` (180) |
| `notation` | `Not Applicable` (5,505), `Flood trace` (301), `<null>` (289), `Flooded area` (165) |
| `det_method` | `Photo-interpretation` (4,630), `Semi-automatic extraction` (1,729) |
| `dmg_src_name` | `Pleiades Neo` (5,376), `Not Applicable` (388), `WorldView-3` (338), `ICEYE` (97) |
| `value` | `<null>` (6,070), `Below 0.50` (206), `0.50 - 1.00` (58), `1.00 - 2.00` (21) |

## Provenance

From the EMS Rapid Mapping API record of EMSR796 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR796_AOI01_GRA_MONIT01_v1.zip`: AOI 01, Grading, monitoring 1, version 1
- `EMSR796_AOI01_GRA_MONIT02_v1.zip`: AOI 01, Grading, monitoring 2, version 1
- `EMSR796_AOI01_GRA_PRODUCT_v2.zip`: AOI 01, Grading, first product, version 2
- `EMSR796_AOI02_GRA_MONIT01_v1.zip`: AOI 02, Grading, monitoring 1, version 1
- `EMSR796_AOI02_GRA_MONIT02_v1.zip`: AOI 02, Grading, monitoring 2, version 1
- `EMSR796_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR796_AOI03_GRA_MONIT01_v2.zip`: AOI 03, Grading, monitoring 1, version 2
- `EMSR796_AOI03_GRA_MONIT02_v1.zip`: AOI 03, Grading, monitoring 2, version 1
- `EMSR796_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR796_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR796_AOI05_DEL_PRODUCT_v1.zip`: AOI 05, Delineation, first product, version 1
- `EMSR796_AOI05_GRA_PRODUCT_v1.zip`: AOI 05, Grading, first product, version 1
- `EMSR796_AOI06_DEL_MONIT01_v2.zip`: AOI 06, Delineation, monitoring 1, version 2
- `EMSR796_AOI06_DEL_MONIT02_v1.zip`: AOI 06, Delineation, monitoring 2, version 1
- `EMSR796_AOI06_DEL_PRODUCT_v1.zip`: AOI 06, Delineation, first product, version 1
- `EMSR796_AOI07_GRA_MONIT01_v1.zip`: AOI 07, Grading, monitoring 1, version 1
- `EMSR796_AOI07_GRA_PRODUCT_v2.zip`: AOI 07, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr796/emsr796-observed-event/collection.json).
