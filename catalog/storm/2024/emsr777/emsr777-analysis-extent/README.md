# EMSR777 Tropical Storm Sara in Belize: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR777](https://mapping.emergency.copernicus.eu/activations/EMSR777/), Tropical Storm Sara in Belize (Storm, Belize): 135 features from 7 product package(s), AOI 01 Belize City, 02 San Ignacio, 03 Benque, 04 Maskall, 05 Crooked Tree. Rows by `source_layer`: imageFootprintA (128), areaOfInterestA (7). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR777. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR777] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr777-analysis-extent.parquet` (GeoParquet), `emsr777-analysis-extent.pmtiles` (tiles, layer `emsr777-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (128), `areaOfInterestA` (7) |
| `product_type` | `DEL` (96), `GRA` (39) |
| `obj_type` | `Not Analysed` (111), `Image Footprint` (17), `<null>` (7) |
| `or_src_name` | `WorldView-2` (84), `WorldView-3` (28), `<null>` (7), `GeoEye-1` (4) |

## Provenance

From the EMS Rapid Mapping API record of EMSR777 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR777_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR777_AOI02_DEL_PRODUCT_v1.zip`: AOI 02, Delineation, first product, version 1
- `EMSR777_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR777_AOI03_GRA_PRODUCT_v2.zip`: AOI 03, Grading, first product, version 2
- `EMSR777_AOI04_DEL_PRODUCT_v1.zip`: AOI 04, Delineation, first product, version 1
- `EMSR777_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR777_AOI05_DEL_PRODUCT_v1.zip`: AOI 05, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr777/emsr777-analysis-extent/collection.json).
