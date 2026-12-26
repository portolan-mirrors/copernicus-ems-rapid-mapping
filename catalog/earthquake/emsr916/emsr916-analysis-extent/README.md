# EMSR916 Earthquake in Colombia: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`notAnalysedA`, `imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR916](https://mapping.emergency.copernicus.eu/activations/EMSR916/), Earthquake in Colombia (Earthquake, Colombia): 119 features from 7 product package(s), AOI 01 Northern Cali, 02 Pereira, 03 Cali Center, 04 Quibdo Centre, 05 Istmina, 06 Buenaventura. Rows by `source_layer`: notAnalysedA (92), imageFootprintA (20), areaOfInterestA (7). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR916. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR916] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr916-analysis-extent.parquet` (GeoParquet), `emsr916-analysis-extent.pmtiles` (tiles, layer `emsr916-analysis-extent`), `styles/default.json`.

## Columns

24 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `notAnalysedA` (92), `imageFootprintA` (20), `areaOfInterestA` (7) |
| `product_type` | `GRA` (119) |
| `obj_type` | `Not Analysed` (92), `Image Footprint` (19), `<null>` (7), `Not Analysed - No data` (1) |
| `or_src_name` | `Pleiades Neo` (58), `Not Applicable` (45), `<null>` (7), `Pleiades-1A-1B` (6) |

## Provenance

From the EMS Rapid Mapping API record of EMSR916 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

- `EMSR916_AOI01_GRA_PRODUCT_v2.zip`: AOI 01, Grading, first product, version 2
- `EMSR916_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR916_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR916_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR916_AOI05_GRA_PRODUCT_v1.zip`: AOI 05, Grading, first product, version 1
- `EMSR916_AOI06_GRA_MONIT01_v2.zip`: AOI 06, Grading, monitoring 1, version 2
- `EMSR916_AOI06_GRA_PRODUCT_v1.zip`: AOI 06, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr916/emsr916-analysis-extent/collection.json).
