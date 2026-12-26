# EMSR675 Wildfire on Rhodes island, Greece: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR675](https://mapping.emergency.copernicus.eu/activations/EMSR675/), Wildfire on Rhodes island, Greece (Wildfire, Greece): 37 features from 11 product package(s), AOI 01 Salakos. Rows by `source_layer`: imageFootprintA (26), areaOfInterestA (11). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR675. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR675] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr675-analysis-extent.parquet` (GeoParquet), `emsr675-analysis-extent.pmtiles` (tiles, layer `emsr675-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (26), `areaOfInterestA` (11) |
| `product_type` | `DEL` (31), `GRA` (4), `FEP` (2) |
| `obj_type` | `Image Footprint` (22), `<null>` (11), `Not Analysed` (4) |
| `or_src_name` | `<null>` (11), `Sentinel-2` (9), `GeoEye-1` (5), `WorldView-3` (4) |

## Provenance

From the EMS Rapid Mapping API record of EMSR675 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR675_AOI01_DEL_MONIT01_v2.zip`: AOI 01, Delineation, monitoring 1, version 2
- `EMSR675_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR675_AOI01_DEL_MONIT03_v1.zip`: AOI 01, Delineation, monitoring 3, version 1
- `EMSR675_AOI01_DEL_MONIT04_v1.zip`: AOI 01, Delineation, monitoring 4, version 1
- `EMSR675_AOI01_DEL_MONIT05_v1.zip`: AOI 01, Delineation, monitoring 5, version 1
- `EMSR675_AOI01_DEL_MONIT06_v1.zip`: AOI 01, Delineation, monitoring 6, version 1
- `EMSR675_AOI01_DEL_MONIT07_v1.zip`: AOI 01, Delineation, monitoring 7, version 1
- `EMSR675_AOI01_DEL_MONIT08_v1.zip`: AOI 01, Delineation, monitoring 8, version 1
- `EMSR675_AOI01_DEL_PRODUCT_v3.zip`: AOI 01, Delineation, first product, version 3
- `EMSR675_AOI01_FEP_PRODUCT_v1.zip`: AOI 01, First Estimate, first product, version 1
- `EMSR675_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr675/emsr675-analysis-extent/collection.json).
