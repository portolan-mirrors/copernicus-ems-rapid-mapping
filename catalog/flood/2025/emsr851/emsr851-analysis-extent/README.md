# EMSR851 Flood in  Sri Lanka: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`notAnalysedA`, `imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR851](https://mapping.emergency.copernicus.eu/activations/EMSR851/), Flood in  Sri Lanka (Flood, Sri Lanka): 591 features from 23 product package(s), AOI 01 Colombo, 02 Kelani Ganga River, 03 Mahaveli Ganga River, 04 Hakgala, 05 Pulmoddai, 06 Angoda, 07 Malwana, 08 Pugoda, 09 Gampola, 10 Pottuvil, 11 Nainakadu, 13 Danowita, 15 Moragahakanda, 17 Saliyawewa, 18 Mannar, 19 Chemmalai, 20 Kaluwa Vaadi, 21 Mihintale. Rows by `source_layer`: notAnalysedA (514), imageFootprintA (54), areaOfInterestA (23). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR851. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR851] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr851-analysis-extent.parquet` (GeoParquet), `emsr851-analysis-extent.pmtiles` (tiles, layer `emsr851-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `notAnalysedA` (514), `imageFootprintA` (54), `areaOfInterestA` (23) |
| `product_type` | `GRA` (443), `DEL` (148) |
| `obj_type` | `Not Analysed` (514), `Image Footprint` (51), `<null>` (23), `Not Analysed - No data` (3) |
| `or_src_name` | `Pleiades Neo` (218), `PlanetScope` (85), `Pleiades-1A-1B` (76), `Legion` (40) |

## Provenance

From the EMS Rapid Mapping API record of EMSR851 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR851_AOI01_GRA_MONIT01_v1.zip`: AOI 01, Grading, monitoring 1, version 1
- `EMSR851_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR851_AOI02_DEL_MONIT01_v1.zip`: AOI 02, Delineation, monitoring 1, version 1
- `EMSR851_AOI02_DEL_PRODUCT_v1.zip`: AOI 02, Delineation, first product, version 1
- `EMSR851_AOI03_DEL_MONIT01_v1.zip`: AOI 03, Delineation, monitoring 1, version 1
- `EMSR851_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR851_AOI05_DEL_PRODUCT_v1.zip`: AOI 05, Delineation, first product, version 1
- `EMSR851_AOI05_GRA_MONIT01_v1.zip`: AOI 05, Grading, monitoring 1, version 1
- `EMSR851_AOI06_GRA_MONIT01_v1.zip`: AOI 06, Grading, monitoring 1, version 1
- `EMSR851_AOI06_GRA_MONIT02_v1.zip`: AOI 06, Grading, monitoring 2, version 1
- `EMSR851_AOI06_GRA_PRODUCT_v1.zip`: AOI 06, Grading, first product, version 1
- `EMSR851_AOI07_GRA_PRODUCT_v1.zip`: AOI 07, Grading, first product, version 1
- `EMSR851_AOI08_GRA_PRODUCT_v1.zip`: AOI 08, Grading, first product, version 1
- `EMSR851_AOI09_GRA_PRODUCT_v1.zip`: AOI 09, Grading, first product, version 1
- `EMSR851_AOI10_GRA_PRODUCT_v1.zip`: AOI 10, Grading, first product, version 1
- `EMSR851_AOI11_GRA_PRODUCT_v1.zip`: AOI 11, Grading, first product, version 1
- `EMSR851_AOI13_GRA_PRODUCT_v1.zip`: AOI 13, Grading, first product, version 1
- `EMSR851_AOI15_GRA_PRODUCT_v1.zip`: AOI 15, Grading, first product, version 1
- `EMSR851_AOI17_GRA_PRODUCT_v1.zip`: AOI 17, Grading, first product, version 1
- `EMSR851_AOI18_GRA_PRODUCT_v1.zip`: AOI 18, Grading, first product, version 1
- `EMSR851_AOI19_GRA_PRODUCT_v1.zip`: AOI 19, Grading, first product, version 1
- `EMSR851_AOI20_GRA_PRODUCT_v1.zip`: AOI 20, Grading, first product, version 1
- `EMSR851_AOI21_GRA_PRODUCT_v1.zip`: AOI 21, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr851/emsr851-analysis-extent/collection.json).
