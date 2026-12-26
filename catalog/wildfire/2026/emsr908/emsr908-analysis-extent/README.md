# EMSR908 Wildfires in Castilla y Leon, Spain and Norte, Portugal: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`, `notAnalysedA`) of the Copernicus EMS Rapid Mapping activation [EMSR908](https://mapping.emergency.copernicus.eu/activations/EMSR908/), Wildfires in Castilla y Leon, Spain and Norte, Portugal (Wildfire, Spain, Portugal): 7 features from 2 product package(s), AOI 01 Fermoselle. Rows by `source_layer`: imageFootprintA (4), areaOfInterestA (2), notAnalysedA (1). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR908. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR908] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr908-analysis-extent.parquet` (GeoParquet), `emsr908-analysis-extent.pmtiles` (tiles, layer `emsr908-analysis-extent`), `styles/default.json`.

## Columns

24 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (4), `areaOfInterestA` (2), `notAnalysedA` (1) |
| `product_type` | `GRA` (4), `FEP` (3) |
| `obj_type` | `Image Footprint` (4), `<null>` (2), `Not Analysed` (1) |
| `or_src_name` | `SPOT-6-7` (3), `Sentinel-2` (2), `<null>` (2) |

## Provenance

From the EMS Rapid Mapping API record of EMSR908 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR908_AOI01_FEP_PRODUCT_v2.zip`: AOI 01, First Estimate, first product, version 2
- `EMSR908_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr908/emsr908-analysis-extent/collection.json).
