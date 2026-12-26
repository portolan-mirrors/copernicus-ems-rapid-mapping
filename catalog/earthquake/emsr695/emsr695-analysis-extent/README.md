# EMSR695 Earthquake in Marrakesh-Safi Region, Morocco: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR695](https://mapping.emergency.copernicus.eu/activations/EMSR695/), Earthquake in Marrakesh-Safi Region, Morocco (Earthquake, Morocco): 27 features from 8 product package(s), AOI 01 Tamarirt, 02 Amizmiz, 03 Asni, 04 Assakoui-Ighil, 05 Aourir, 06 Imzilene, 07 Talat-NYaaqoub, 08 Tahnaout. Rows by `source_layer`: imageFootprintA (19), areaOfInterestA (8). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR695. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR695] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr695-analysis-extent.parquet` (GeoParquet), `emsr695-analysis-extent.pmtiles` (tiles, layer `emsr695-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (19), `areaOfInterestA` (8) |
| `product_type` | `GRA` (27) |
| `obj_type` | `Image Footprint` (16), `<null>` (8), `Not Analysed - No data` (3) |
| `or_src_name` | `<null>` (8), `Pleiades-1A-1B` (6), `ESRI World Imagery` (6), `Other` (4) |

## Provenance

From the EMS Rapid Mapping API record of EMSR695 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

- `EMSR695_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR695_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR695_AOI03_GRA_PRODUCT_v4.zip`: AOI 03, Grading, first product, version 4
- `EMSR695_AOI04_GRA_PRODUCT_v3.zip`: AOI 04, Grading, first product, version 3
- `EMSR695_AOI05_GRA_PRODUCT_v2.zip`: AOI 05, Grading, first product, version 2
- `EMSR695_AOI06_GRA_PRODUCT_v2.zip`: AOI 06, Grading, first product, version 2
- `EMSR695_AOI07_GRA_PRODUCT_v2.zip`: AOI 07, Grading, first product, version 2
- `EMSR695_AOI08_GRA_PRODUCT_v2.zip`: AOI 08, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr695/emsr695-analysis-extent/collection.json).
