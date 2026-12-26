# EMSR781 Tropical Cyclone CHIDO in Mozambique: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR781](https://mapping.emergency.copernicus.eu/activations/EMSR781/), Tropical Cyclone CHIDO in Mozambique (Storm, Mozambique): 109 features from 8 product package(s), AOI 01 Pemba, 03 Metuge, 04 Mieze, 05 Mecufi, 06 Chiure, 07 Namapa, 08 Lurio, 09 Odinepa. Rows by `source_layer`: imageFootprintA (101), areaOfInterestA (8). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR781. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR781] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr781-analysis-extent.parquet` (GeoParquet), `emsr781-analysis-extent.pmtiles` (tiles, layer `emsr781-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (101), `areaOfInterestA` (8) |
| `product_type` | `GRA` (106), `DEL` (3) |
| `obj_type` | `Not Analysed` (83), `Image Footprint` (17), `<null>` (8), `Not Analysed - No data` (1) |
| `or_src_name` | `WorldView-3` (71), `Pleiades-1A-1B` (12), `<null>` (8), `Not Applicable` (7) |

## Provenance

From the EMS Rapid Mapping API record of EMSR781 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR781_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR781_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR781_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR781_AOI05_GRA_PRODUCT_v2.zip`: AOI 05, Grading, first product, version 2
- `EMSR781_AOI06_GRA_PRODUCT_v1.zip`: AOI 06, Grading, first product, version 1
- `EMSR781_AOI07_GRA_PRODUCT_v1.zip`: AOI 07, Grading, first product, version 1
- `EMSR781_AOI08_GRA_PRODUCT_v1.zip`: AOI 08, Grading, first product, version 1
- `EMSR781_AOI09_GRA_PRODUCT_v1.zip`: AOI 09, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr781/emsr781-analysis-extent/collection.json).
