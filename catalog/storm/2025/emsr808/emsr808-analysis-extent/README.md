# EMSR808 Storm in Gironde Coast, France: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR808](https://mapping.emergency.copernicus.eu/activations/EMSR808/), Storm in Gironde Coast, France (Storm, France): 19 features from 5 product package(s), AOI 01 Lacanau, 03 Carcans, 04 Sainte Helene, 05 Le Porge, 07 Gujan Mestras. Rows by `source_layer`: imageFootprintA (14), areaOfInterestA (5). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR808. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR808] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr808-analysis-extent.parquet` (GeoParquet), `emsr808-analysis-extent.pmtiles` (tiles, layer `emsr808-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (14), `areaOfInterestA` (5) |
| `product_type` | `GRA` (15), `DEL` (4) |
| `obj_type` | `Image Footprint` (14), `<null>` (5) |
| `or_src_name` | `<null>` (5), `Pleiades Neo` (3), `SPOT-6-7` (3), `Pleiades-1A-1B` (2) |

## Provenance

From the EMS Rapid Mapping API record of EMSR808 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR808_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR808_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR808_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR808_AOI05_GRA_PRODUCT_v1.zip`: AOI 05, Grading, first product, version 1
- `EMSR808_AOI07_GRA_PRODUCT_v1.zip`: AOI 07, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2025/emsr808/emsr808-analysis-extent/collection.json).
