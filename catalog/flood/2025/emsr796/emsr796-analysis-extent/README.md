# EMSR796 Flood In Ecuador: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`notAnalysedA`, `imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR796](https://mapping.emergency.copernicus.eu/activations/EMSR796/), Flood In Ecuador (Flood, Ecuador): 490 features from 17 product package(s), AOI 01 Celica, 02 Portovelo, 03 San Roque, 04 Chaguarpamba, 05 Balsas, 06 Milagro, 07 Olmedo. Rows by `source_layer`: notAnalysedA (284), imageFootprintA (189), areaOfInterestA (17). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR796. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR796] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr796-analysis-extent.parquet` (GeoParquet), `emsr796-analysis-extent.pmtiles` (tiles, layer `emsr796-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `notAnalysedA` (284), `imageFootprintA` (189), `areaOfInterestA` (17) |
| `product_type` | `GRA` (473), `DEL` (17) |
| `obj_type` | `Not Analysed` (422), `Image Footprint` (49), `<null>` (17), `Not Analysed - No data` (2) |
| `or_src_name` | `Pleiades Neo` (259), `Not Applicable` (158), `Pleiades-1A-1B` (28), `WorldView-3` (19) |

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

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr796/emsr796-analysis-extent/collection.json).
