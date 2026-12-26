# EMSR927 Flood in Nepal: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`notAnalysedA`, `imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR927](https://mapping.emergency.copernicus.eu/activations/EMSR927/), Flood in Nepal (Flood, Nepal): 98 features from 6 product package(s), AOI 01 Syapru Besi, 02 Timure, 03 Bidur, 05 Phosretar. Rows by `source_layer`: notAnalysedA (74), imageFootprintA (18), areaOfInterestA (6). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR927. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR927] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr927-analysis-extent.parquet` (GeoParquet), `emsr927-analysis-extent.pmtiles` (tiles, layer `emsr927-analysis-extent`), `styles/default.json`.

## Columns

24 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `notAnalysedA` (74), `imageFootprintA` (18), `areaOfInterestA` (6) |
| `product_type` | `GRA` (98) |
| `obj_type` | `Not Analysed` (74), `Image Footprint` (18), `<null>` (6) |
| `or_src_name` | `Legion` (30), `Pleiades-1A-1B` (28), `Pleiades Neo` (19), `<null>` (6) |

## Provenance

From the EMS Rapid Mapping API record of EMSR927 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR927_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR927_AOI02_GRA_PRODUCT_v2.zip`: AOI 02, Grading, first product, version 2
- `EMSR927_AOI03_GRA_MONIT01_v1.zip`: AOI 03, Grading, monitoring 1, version 1
- `EMSR927_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR927_AOI05_GRA_MONIT01_v2.zip`: AOI 05, Grading, monitoring 1, version 2
- `EMSR927_AOI05_GRA_PRODUCT_v3.zip`: AOI 05, Grading, first product, version 3

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr927/emsr927-analysis-extent/collection.json).
