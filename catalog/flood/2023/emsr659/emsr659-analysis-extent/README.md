# EMSR659 Flood in Emilia-Romagna, Italy: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR659](https://mapping.emergency.copernicus.eu/activations/EMSR659/), Flood in Emilia-Romagna, Italy (Flood, Italy): 58 features from 12 product package(s), AOI 01 Spazzate-Sassatelli, 02 Lamone-Faenza, 03 Bagnacavallo, 04 Idice-Molinella, 05 Modigliana, 06 Fontanelice, 07 Pianoro. Rows by `source_layer`: imageFootprintA (46), areaOfInterestA (12). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR659. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR659] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr659-analysis-extent.parquet` (GeoParquet), `emsr659-analysis-extent.pmtiles` (tiles, layer `emsr659-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (46), `areaOfInterestA` (12) |
| `product_type` | `GRA` (39), `DEL` (17), `FEP` (2) |
| `obj_type` | `Image Footprint` (26), `Not Analysed` (20), `<null>` (12) |
| `or_src_name` | `Pleiades-1A-1B` (28), `<null>` (12), `ESRI World Imagery` (6), `Aerial Imagery` (4) |

## Provenance

From the EMS Rapid Mapping API record of EMSR659 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR659_AOI01_DEL_PRODUCT_v2.zip`: AOI 01, Delineation, first product, version 2
- `EMSR659_AOI01_GRA_PRODUCT_v2.zip`: AOI 01, Grading, first product, version 2
- `EMSR659_AOI02_DEL_PRODUCT_v2.zip`: AOI 02, Delineation, first product, version 2
- `EMSR659_AOI02_GRA_PRODUCT_v2.zip`: AOI 02, Grading, first product, version 2
- `EMSR659_AOI03_DEL_PRODUCT_v1.zip`: AOI 03, Delineation, first product, version 1
- `EMSR659_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR659_AOI04_DEL_PRODUCT_v1.zip`: AOI 04, Delineation, first product, version 1
- `EMSR659_AOI04_FEP_PRODUCT_v1.zip`: AOI 04, First Estimate, first product, version 1
- `EMSR659_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR659_AOI05_GRA_PRODUCT_v2.zip`: AOI 05, Grading, first product, version 2
- `EMSR659_AOI06_GRA_PRODUCT_v1.zip`: AOI 06, Grading, first product, version 1
- `EMSR659_AOI07_GRA_PRODUCT_v1.zip`: AOI 07, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr659/emsr659-analysis-extent/collection.json).
