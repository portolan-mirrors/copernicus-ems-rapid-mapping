# EMSR863 Tropical Cyclone FYTIA in  Madagascar: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`, `notAnalysedA`) of the Copernicus EMS Rapid Mapping activation [EMSR863](https://mapping.emergency.copernicus.eu/activations/EMSR863/), Tropical Cyclone FYTIA in  Madagascar (Storm, Madagascar): 10 features from 3 product package(s), AOI 02 Manakambahiny, 03 Amboditavolo, 20 Ambato Boeny. Rows by `source_layer`: imageFootprintA (6), areaOfInterestA (3), notAnalysedA (1). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR863. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR863] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr863-analysis-extent.parquet` (GeoParquet), `emsr863-analysis-extent.pmtiles` (tiles, layer `emsr863-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (6), `areaOfInterestA` (3), `notAnalysedA` (1) |
| `product_type` | `GRA` (10) |
| `obj_type` | `Image Footprint` (6), `<null>` (3), `Not Analysed` (1) |
| `or_src_name` | `Legion` (4), `ESRI World Imagery` (3), `<null>` (3) |

## Provenance

From the EMS Rapid Mapping API record of EMSR863 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR863_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR863_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR863_AOI20_GRA_PRODUCT_v1.zip`: AOI 20, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2026/emsr863/emsr863-analysis-extent/collection.json).
