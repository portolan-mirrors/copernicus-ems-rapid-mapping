# EMSR782 Earthquake in Vanuatu: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR782](https://mapping.emergency.copernicus.eu/activations/EMSR782/), Earthquake in Vanuatu (Earthquake, Vanuatu): 129 features from 3 product package(s), AOI 01 Port Vila, 03 Rentapao, 05 Eton. Rows by `source_layer`: imageFootprintA (126), areaOfInterestA (3). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR782. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR782] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr782-analysis-extent.parquet` (GeoParquet), `emsr782-analysis-extent.pmtiles` (tiles, layer `emsr782-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (126), `areaOfInterestA` (3) |
| `product_type` | `GRA` (129) |
| `obj_type` | `Not Analysed` (115), `Image Footprint` (6), `Not Analysed - No data` (5), `<null>` (3) |
| `or_src_name` | `Not Applicable` (61), `Pleiades Neo` (61), `<null>` (3), `Pleiades-1A-1B` (2) |

## Provenance

From the EMS Rapid Mapping API record of EMSR782 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

- `EMSR782_AOI01_GRA_PRODUCT_v2.zip`: AOI 01, Grading, first product, version 2
- `EMSR782_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR782_AOI05_GRA_PRODUCT_v1.zip`: AOI 05, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr782/emsr782-analysis-extent/collection.json).
