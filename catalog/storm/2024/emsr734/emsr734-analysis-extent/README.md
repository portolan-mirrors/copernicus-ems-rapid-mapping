# EMSR734 Tropical Cyclone BERYL-24, Caribbean and Central America.: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR734](https://mapping.emergency.copernicus.eu/activations/EMSR734/), Tropical Cyclone BERYL-24, Caribbean and Central America. (Storm, Mexico, Saint Vincent and the Grenadines, Grenada, Barbados, Jamaica): 158 features from 9 product package(s), AOI 02 Carriacou, 03 Petite Martinique, 04 Union Island, 06 Mayreau, 07 Canouan, 08 Mustique, 09 Bequia, 12 Salt Savannah, 17 Campeche. Rows by `source_layer`: imageFootprintA (149), areaOfInterestA (9). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR734. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR734] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr734-analysis-extent.parquet` (GeoParquet), `emsr734-analysis-extent.pmtiles` (tiles, layer `emsr734-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (149), `areaOfInterestA` (9) |
| `product_type` | `GRA` (158) |
| `obj_type` | `Not Analysed` (129), `Image Footprint` (19), `<null>` (9), `Not Analysed - No data` (1) |
| `or_src_name` | `Pleiades-1A-1B` (65), `GeoEye-1` (48), `WorldView-2` (17), `Not Applicable` (12) |

## Provenance

From the EMS Rapid Mapping API record of EMSR734 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR734_AOI02_GRA_PRODUCT_v2.zip`: AOI 02, Grading, first product, version 2
- `EMSR734_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR734_AOI04_GRA_PRODUCT_v3.zip`: AOI 04, Grading, first product, version 3
- `EMSR734_AOI06_GRA_PRODUCT_v3.zip`: AOI 06, Grading, first product, version 3
- `EMSR734_AOI07_GRA_PRODUCT_v1.zip`: AOI 07, Grading, first product, version 1
- `EMSR734_AOI08_GRA_PRODUCT_v1.zip`: AOI 08, Grading, first product, version 1
- `EMSR734_AOI09_GRA_PRODUCT_v2.zip`: AOI 09, Grading, first product, version 2
- `EMSR734_AOI12_GRA_PRODUCT_v2.zip`: AOI 12, Grading, first product, version 2
- `EMSR734_AOI17_GRA_PRODUCT_v1.zip`: AOI 17, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr734/emsr734-analysis-extent/collection.json).
