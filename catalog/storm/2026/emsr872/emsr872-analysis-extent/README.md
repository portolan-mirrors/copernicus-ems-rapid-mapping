# EMSR872 Tropical Cyclone Sinlaku in Micronesia: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`notAnalysedA`, `imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR872](https://mapping.emergency.copernicus.eu/activations/EMSR872/), Tropical Cyclone Sinlaku in Micronesia (Storm, Micronesia): 85 features from 11 product package(s), AOI 01 Parem, 02 Udot, 03 Uman, 04 Nukaf, 05 Fana Panges, 06 Romonum, 07 Weno, 08 Tonowas, 09 Fefan, 15 Ruo. Rows by `source_layer`: notAnalysedA (49), imageFootprintA (25), areaOfInterestA (11). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR872. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR872] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr872-analysis-extent.parquet` (GeoParquet), `emsr872-analysis-extent.pmtiles` (tiles, layer `emsr872-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `notAnalysedA` (49), `imageFootprintA` (25), `areaOfInterestA` (11) |
| `product_type` | `GRA` (85) |
| `obj_type` | `Not Analysed` (49), `Image Footprint` (23), `<null>` (11), `Not Analysed - No data` (2) |
| `or_src_name` | `WorldView-2` (33), `WorldView-3` (22), `<null>` (11), `Legion` (11) |

## Provenance

From the EMS Rapid Mapping API record of EMSR872 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR872_AOI01_GRA_PRODUCT_v2.zip`: AOI 01, Grading, first product, version 2
- `EMSR872_AOI02_GRA_MONIT01_v1.zip`: AOI 02, Grading, monitoring 1, version 1
- `EMSR872_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR872_AOI03_GRA_PRODUCT_v2.zip`: AOI 03, Grading, first product, version 2
- `EMSR872_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR872_AOI05_GRA_PRODUCT_v1.zip`: AOI 05, Grading, first product, version 1
- `EMSR872_AOI06_GRA_PRODUCT_v2.zip`: AOI 06, Grading, first product, version 2
- `EMSR872_AOI07_GRA_PRODUCT_v2.zip`: AOI 07, Grading, first product, version 2
- `EMSR872_AOI08_GRA_PRODUCT_v3.zip`: AOI 08, Grading, first product, version 3
- `EMSR872_AOI09_GRA_PRODUCT_v3.zip`: AOI 09, Grading, first product, version 3
- `EMSR872_AOI15_GRA_PRODUCT_v1.zip`: AOI 15, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2026/emsr872/emsr872-analysis-extent/collection.json).
