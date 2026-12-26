# EMSR839 Earthquake in Afghanistan: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`notAnalysedA`, `imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR839](https://mapping.emergency.copernicus.eu/activations/EMSR839/), Earthquake in Afghanistan (Earthquake, Afghanistan): 136 features from 17 product package(s), AOI 01 Dona'i, 02 Babur, 05 Kuz Kunar, 06 Nakamora Park, 07 Bamba Kot, 08 Daruntah Dam, 09 Garangal, 10 Asadabad, 11 Chapa Dara, 12 Surdan park. Rows by `source_layer`: notAnalysedA (88), imageFootprintA (31), areaOfInterestA (17). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR839. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR839] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr839-analysis-extent.parquet` (GeoParquet), `emsr839-analysis-extent.pmtiles` (tiles, layer `emsr839-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `notAnalysedA` (88), `imageFootprintA` (31), `areaOfInterestA` (17) |
| `product_type` | `GRA` (113), `REF` (23) |
| `obj_type` | `Not Analysed` (88), `Image Footprint` (27), `<null>` (17), `Not Analysed - No data` (4) |
| `or_src_name` | `WorldView-2` (82), `<null>` (17), `WorldView-3` (14), `ESRI World Imagery` (11) |

## Provenance

From the EMS Rapid Mapping API record of EMSR839 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

- `EMSR839_AOI01_REF_PRODUCT_v1.zip`: AOI 01, Reference, first product, version 1
- `EMSR839_AOI02_REF_PRODUCT_v1.zip`: AOI 02, Reference, first product, version 1
- `EMSR839_AOI05_GRA_PRODUCT_v2.zip`: AOI 05, Grading, first product, version 2
- `EMSR839_AOI05_REF_PRODUCT_v1.zip`: AOI 05, Reference, first product, version 1
- `EMSR839_AOI06_REF_PRODUCT_v1.zip`: AOI 06, Reference, first product, version 1
- `EMSR839_AOI07_GRA_MONIT01_v2.zip`: AOI 07, Grading, monitoring 1, version 2
- `EMSR839_AOI07_REF_PRODUCT_v1.zip`: AOI 07, Reference, first product, version 1
- `EMSR839_AOI08_REF_PRODUCT_v1.zip`: AOI 08, Reference, first product, version 1
- `EMSR839_AOI09_GRA_PRODUCT_v1.zip`: AOI 09, Grading, first product, version 1
- `EMSR839_AOI09_REF_PRODUCT_v1.zip`: AOI 09, Reference, first product, version 1
- `EMSR839_AOI10_GRA_MONIT01_v1.zip`: AOI 10, Grading, monitoring 1, version 1
- `EMSR839_AOI10_GRA_PRODUCT_v1.zip`: AOI 10, Grading, first product, version 1
- `EMSR839_AOI10_REF_PRODUCT_v2.zip`: AOI 10, Reference, first product, version 2
- `EMSR839_AOI11_GRA_PRODUCT_v1.zip`: AOI 11, Grading, first product, version 1
- `EMSR839_AOI11_REF_PRODUCT_v2.zip`: AOI 11, Reference, first product, version 2
- `EMSR839_AOI12_GRA_PRODUCT_v2.zip`: AOI 12, Grading, first product, version 2
- `EMSR839_AOI12_REF_PRODUCT_v1.zip`: AOI 12, Reference, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr839/emsr839-analysis-extent/collection.json).
