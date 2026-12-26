# EMSR715 Wildfire in Valparaiso region, Chile: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR715](https://mapping.emergency.copernicus.eu/activations/EMSR715/), Wildfire in Valparaiso region, Chile (Wildfire, Chile): 467 features from 8 product package(s), AOI 01 Valparaiso, 02 Santa Cruz, 03 Malalcahuello. Rows by `source_layer`: imageFootprintA (459), areaOfInterestA (8). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR715. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR715] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr715-analysis-extent.parquet` (GeoParquet), `emsr715-analysis-extent.pmtiles` (tiles, layer `emsr715-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (459), `areaOfInterestA` (8) |
| `product_type` | `GRA` (439), `DEL` (16), `FEP` (12) |
| `obj_type` | `Not Analysed` (439), `Image Footprint` (16), `<null>` (8), `Not Analysed - No data` (4) |
| `or_src_name` | `Sentinel-2` (435), `WorldView-2` (16), `<null>` (8), `SPOT-6-7` (4) |

## Provenance

From the EMS Rapid Mapping API record of EMSR715 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR715_AOI01_DEL_PRODUCT_v2.zip`: AOI 01, Delineation, first product, version 2
- `EMSR715_AOI01_FEP_PRODUCT_v1.zip`: AOI 01, First Estimate, first product, version 1
- `EMSR715_AOI01_GRA_PRODUCT_v3.zip`: AOI 01, Grading, first product, version 3
- `EMSR715_AOI02_DEL_PRODUCT_v2.zip`: AOI 02, Delineation, first product, version 2
- `EMSR715_AOI02_FEP_PRODUCT_v1.zip`: AOI 02, First Estimate, first product, version 1
- `EMSR715_AOI02_GRA_PRODUCT_v2.zip`: AOI 02, Grading, first product, version 2
- `EMSR715_AOI03_FEP_PRODUCT_v2.zip`: AOI 03, First Estimate, first product, version 2
- `EMSR715_AOI03_GRA_PRODUCT_v2.zip`: AOI 03, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr715/emsr715-analysis-extent/collection.json).
