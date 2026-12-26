# EMSR858 Flood in  Southern Italy: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`notAnalysedA`, `imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR858](https://mapping.emergency.copernicus.eu/activations/EMSR858/), Flood in  Southern Italy (Flood, Italy): 44 features from 7 product package(s), AOI 08 Muravera, 10 Orosei, 12 Capo Comino, 13 Quirra, 14 Capoterra. Rows by `source_layer`: notAnalysedA (22), imageFootprintA (15), areaOfInterestA (7). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR858. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR858] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr858-analysis-extent.parquet` (GeoParquet), `emsr858-analysis-extent.pmtiles` (tiles, layer `emsr858-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `notAnalysedA` (22), `imageFootprintA` (15), `areaOfInterestA` (7) |
| `product_type` | `GRA` (35), `DEL` (9) |
| `obj_type` | `Not Analysed` (22), `Image Footprint` (15), `<null>` (7) |
| `or_src_name` | `Pleiades Neo` (22), `<null>` (7), `Pleiades-1A-1B` (4), `ICEYE` (3) |

## Provenance

From the EMS Rapid Mapping API record of EMSR858 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR858_AOI08_DEL_PRODUCT_v1.zip`: AOI 08, Delineation, first product, version 1
- `EMSR858_AOI08_GRA_PRODUCT_v1.zip`: AOI 08, Grading, first product, version 1
- `EMSR858_AOI10_DEL_PRODUCT_v1.zip`: AOI 10, Delineation, first product, version 1
- `EMSR858_AOI10_GRA_PRODUCT_v1.zip`: AOI 10, Grading, first product, version 1
- `EMSR858_AOI12_GRA_PRODUCT_v1.zip`: AOI 12, Grading, first product, version 1
- `EMSR858_AOI13_DEL_PRODUCT_v1.zip`: AOI 13, Delineation, first product, version 1
- `EMSR858_AOI14_GRA_PRODUCT_v2.zip`: AOI 14, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr858/emsr858-analysis-extent/collection.json).
