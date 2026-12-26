# EMSR877 Public Event in Burgenland, Austria: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`notAnalysedA`, `imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR877](https://mapping.emergency.copernicus.eu/activations/EMSR877/), Public Event in Burgenland, Austria (Other, Austria): 44 features from 6 product package(s), AOI 01 Pannonia Fields II. Rows by `source_layer`: notAnalysedA (25), imageFootprintA (13), areaOfInterestA (6). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR877. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR877] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr877-analysis-extent.parquet` (GeoParquet), `emsr877-analysis-extent.pmtiles` (tiles, layer `emsr877-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `notAnalysedA` (25), `imageFootprintA` (13), `areaOfInterestA` (6) |
| `product_type` | `GRA` (44) |
| `obj_type` | `Not Analysed` (25), `Image Footprint` (13), `<null>` (6) |
| `or_src_name` | `Pleiades Neo` (38), `<null>` (6) |

## Provenance

From the EMS Rapid Mapping API record of EMSR877 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

- `EMSR877_AOI01_GRA_MONIT01_v2.zip`: AOI 01, Grading, monitoring 1, version 2
- `EMSR877_AOI01_GRA_MONIT02_v2.zip`: AOI 01, Grading, monitoring 2, version 2
- `EMSR877_AOI01_GRA_MONIT03_v1.zip`: AOI 01, Grading, monitoring 3, version 1
- `EMSR877_AOI01_GRA_MONIT04_v1.zip`: AOI 01, Grading, monitoring 4, version 1
- `EMSR877_AOI01_GRA_MONIT05_v2.zip`: AOI 01, Grading, monitoring 5, version 2
- `EMSR877_AOI01_GRA_PRODUCT_v2.zip`: AOI 01, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/other/emsr877/emsr877-analysis-extent/collection.json).
