# EMSR935 Flood in Alicante-Valencia Regions, Spain: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`, `notAnalysedA`) of the Copernicus EMS Rapid Mapping activation [EMSR935](https://mapping.emergency.copernicus.eu/activations/EMSR935/), Flood in Alicante-Valencia Regions, Spain (Flood, Spain): 8 features from 2 product package(s), AOI 01 Moraira, 02 Gandia. Rows by `source_layer`: imageFootprintA (5), areaOfInterestA (2), notAnalysedA (1). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR935. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR935] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr935-analysis-extent.parquet` (GeoParquet), `emsr935-analysis-extent.pmtiles` (tiles, layer `emsr935-analysis-extent`), `styles/default.json`.

## Columns

24 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (5), `areaOfInterestA` (2), `notAnalysedA` (1) |
| `product_type` | `DEL` (4), `GRA` (4) |
| `obj_type` | `Image Footprint` (5), `<null>` (2), `Not Analysed` (1) |
| `or_src_name` | `SPOT-6-7` (3), `<null>` (2), `ESRI World Imagery` (2), `GeoEye-1` (1) |

## Provenance

From the EMS Rapid Mapping API record of EMSR935 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR935_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR935_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr935/emsr935-analysis-extent/collection.json).
