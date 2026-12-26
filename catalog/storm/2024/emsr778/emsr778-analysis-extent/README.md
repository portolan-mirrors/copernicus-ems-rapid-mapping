# EMSR778 Tropical Storm Sara in Honduras: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR778](https://mapping.emergency.copernicus.eu/activations/EMSR778/), Tropical Storm Sara in Honduras (Storm, Honduras): 39 features from 9 product package(s), AOI 01 Gracias a Dios, 02 Trujillo, 03 Atlantida, 05 San Pedro Sula, 06 Yoro, 09 Choluteca, 10 Choloma, 11 San Esteban, 12 Lepaguare. Rows by `source_layer`: imageFootprintA (30), areaOfInterestA (9). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR778. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR778] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr778-analysis-extent.parquet` (GeoParquet), `emsr778-analysis-extent.pmtiles` (tiles, layer `emsr778-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (30), `areaOfInterestA` (9) |
| `product_type` | `FEP` (25), `DEL` (14) |
| `obj_type` | `Image Footprint` (25), `<null>` (9), `Not Analysed - No data` (5) |
| `or_src_name` | `Sentinel-2` (13), `Sentinel-1` (12), `<null>` (9), `Not Applicable` (2) |

## Provenance

From the EMS Rapid Mapping API record of EMSR778 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR778_AOI01_FEP_PRODUCT_v1.zip`: AOI 01, First Estimate, first product, version 1
- `EMSR778_AOI02_FEP_PRODUCT_v2.zip`: AOI 02, First Estimate, first product, version 2
- `EMSR778_AOI03_FEP_PRODUCT_v1.zip`: AOI 03, First Estimate, first product, version 1
- `EMSR778_AOI05_FEP_PRODUCT_v2.zip`: AOI 05, First Estimate, first product, version 2
- `EMSR778_AOI06_FEP_PRODUCT_v1.zip`: AOI 06, First Estimate, first product, version 1
- `EMSR778_AOI09_DEL_PRODUCT_v1.zip`: AOI 09, Delineation, first product, version 1
- `EMSR778_AOI10_DEL_PRODUCT_v1.zip`: AOI 10, Delineation, first product, version 1
- `EMSR778_AOI11_DEL_PRODUCT_v1.zip`: AOI 11, Delineation, first product, version 1
- `EMSR778_AOI12_DEL_PRODUCT_v1.zip`: AOI 12, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr778/emsr778-analysis-extent/collection.json).
