# EMSR930 Storm in Basilicata, Italy.: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `notAnalysedA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR930](https://mapping.emergency.copernicus.eu/activations/EMSR930/), Storm in Basilicata, Italy. (Storm, Italy): 25 features from 3 product package(s), AOI 01 Policoro, 02 Scanzano Jonico. Rows by `source_layer`: imageFootprintA (13), notAnalysedA (9), areaOfInterestA (3). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR930. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR930] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr930-analysis-extent.parquet` (GeoParquet), `emsr930-analysis-extent.pmtiles` (tiles, layer `emsr930-analysis-extent`), `styles/default.json`.

## Columns

24 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (13), `notAnalysedA` (9), `areaOfInterestA` (3) |
| `product_type` | `GRA` (25) |
| `obj_type` | `Image Footprint` (13), `Not Analysed` (9), `<null>` (3) |
| `or_src_name` | `Legion` (14), `WorldView-3` (4), `<null>` (3), `Pleiades-1A-1B` (3) |

## Provenance

From the EMS Rapid Mapping API record of EMSR930 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR930_AOI01_GRA_MONIT01_v1.zip`: AOI 01, Grading, monitoring 1, version 1
- `EMSR930_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR930_AOI02_GRA_PRODUCT_v2.zip`: AOI 02, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2026/emsr930/emsr930-analysis-extent/collection.json).
