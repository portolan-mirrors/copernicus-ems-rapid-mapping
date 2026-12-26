# EMSR664 Flood in Italy: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR664](https://mapping.emergency.copernicus.eu/activations/EMSR664/), Flood in Italy (Flood, Italy): 199 features from 12 product package(s), AOI 01 Forlì, 02 Lugo, 03 Castel Bolognese, 04 Faenza, 05 Cesena, 06 Budrio, 07 Ravenna, 08 Montalbano. Rows by `source_layer`: imageFootprintA (187), areaOfInterestA (12). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR664. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR664] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr664-analysis-extent.parquet` (GeoParquet), `emsr664-analysis-extent.pmtiles` (tiles, layer `emsr664-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (187), `areaOfInterestA` (12) |
| `product_type` | `GRA` (171), `DEL` (28) |
| `obj_type` | `Not Analysed` (118), `Image Footprint` (39), `Not Analysed - No data` (30), `<null>` (12) |
| `or_src_name` | `SPOT-6-7` (126), `WorldView-2` (23), `COSMO-SkyMed` (14), `<null>` (12) |

## Provenance

From the EMS Rapid Mapping API record of EMSR664 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR664_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR664_AOI01_DEL_MONIT02_v2.zip`: AOI 01, Delineation, monitoring 2, version 2
- `EMSR664_AOI01_DEL_MONIT03_v1.zip`: AOI 01, Delineation, monitoring 3, version 1
- `EMSR664_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR664_AOI01_GRA_PRODUCT_v2.zip`: AOI 01, Grading, first product, version 2
- `EMSR664_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR664_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR664_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR664_AOI05_GRA_PRODUCT_v2.zip`: AOI 05, Grading, first product, version 2
- `EMSR664_AOI06_GRA_PRODUCT_v1.zip`: AOI 06, Grading, first product, version 1
- `EMSR664_AOI07_GRA_PRODUCT_v2.zip`: AOI 07, Grading, first product, version 2
- `EMSR664_AOI08_GRA_PRODUCT_v1.zip`: AOI 08, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr664/emsr664-analysis-extent/collection.json).
