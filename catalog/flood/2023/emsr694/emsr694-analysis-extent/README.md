# EMSR694 Flood in Spain: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR694](https://mapping.emergency.copernicus.eu/activations/EMSR694/), Flood in Spain (Flood, Spain): 102 features from 2 product package(s), AOI 02 Calalberche, 03 El Alamo. Rows by `source_layer`: imageFootprintA (100), areaOfInterestA (2). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR694. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR694] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr694-analysis-extent.parquet` (GeoParquet), `emsr694-analysis-extent.pmtiles` (tiles, layer `emsr694-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (100), `areaOfInterestA` (2) |
| `product_type` | `GRA` (102) |
| `obj_type` | `Not Analysed` (95), `Image Footprint` (4), `<null>` (2), `Not Analysed - No data` (1) |
| `or_src_name` | `Pleiades-1A-1B` (99), `<null>` (2), `ESRI World Imagery` (1) |

## Provenance

From the EMS Rapid Mapping API record of EMSR694 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR694_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR694_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr694/emsr694-analysis-extent/collection.json).
