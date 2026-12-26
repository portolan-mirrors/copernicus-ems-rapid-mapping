# EMSR740 Wildfire in the Slavyanka Mountain, Bulgaria and Greece: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR740](https://mapping.emergency.copernicus.eu/activations/EMSR740/), Wildfire in the Slavyanka Mountain, Bulgaria and Greece (Wildfire, Bulgaria): 210 features from 21 product package(s), AOI 01 Slavyanka Mountain, 02 Karpelevo. Rows by `source_layer`: imageFootprintA (189), areaOfInterestA (21). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR740. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR740] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr740-analysis-extent.parquet` (GeoParquet), `emsr740-analysis-extent.pmtiles` (tiles, layer `emsr740-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (189), `areaOfInterestA` (21) |
| `product_type` | `DEL` (205), `GRA` (5) |
| `obj_type` | `Not Analysed` (147), `Image Footprint` (42), `<null>` (21) |
| `or_src_name` | `Pleiades-1A-1B` (71), `WorldView-2` (48), `GeoEye-1` (33), `Sentinel-2` (27) |

## Provenance

From the EMS Rapid Mapping API record of EMSR740 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR740_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR740_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR740_AOI01_DEL_MONIT03_v1.zip`: AOI 01, Delineation, monitoring 3, version 1
- `EMSR740_AOI01_DEL_MONIT04_v1.zip`: AOI 01, Delineation, monitoring 4, version 1
- `EMSR740_AOI01_DEL_MONIT05_v1.zip`: AOI 01, Delineation, monitoring 5, version 1
- `EMSR740_AOI01_DEL_MONIT06_v1.zip`: AOI 01, Delineation, monitoring 6, version 1
- `EMSR740_AOI01_DEL_MONIT07_v1.zip`: AOI 01, Delineation, monitoring 7, version 1
- `EMSR740_AOI01_DEL_MONIT08_v1.zip`: AOI 01, Delineation, monitoring 8, version 1
- `EMSR740_AOI01_DEL_MONIT09_v1.zip`: AOI 01, Delineation, monitoring 9, version 1
- `EMSR740_AOI01_DEL_MONIT10_v1.zip`: AOI 01, Delineation, monitoring 10, version 1
- `EMSR740_AOI01_DEL_MONIT11_v1.zip`: AOI 01, Delineation, monitoring 11, version 1
- `EMSR740_AOI01_DEL_MONIT12_v2.zip`: AOI 01, Delineation, monitoring 12, version 2
- `EMSR740_AOI01_DEL_MONIT13_v1.zip`: AOI 01, Delineation, monitoring 13, version 1
- `EMSR740_AOI01_DEL_MONIT14_v1.zip`: AOI 01, Delineation, monitoring 14, version 1
- `EMSR740_AOI01_DEL_MONIT15_v1.zip`: AOI 01, Delineation, monitoring 15, version 1
- `EMSR740_AOI01_DEL_MONIT16_v1.zip`: AOI 01, Delineation, monitoring 16, version 1
- `EMSR740_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR740_AOI02_DEL_MONIT01_v1.zip`: AOI 02, Delineation, monitoring 1, version 1
- `EMSR740_AOI02_DEL_MONIT02_v1.zip`: AOI 02, Delineation, monitoring 2, version 1
- `EMSR740_AOI02_DEL_PRODUCT_v1.zip`: AOI 02, Delineation, first product, version 1
- `EMSR740_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr740/emsr740-analysis-extent/collection.json).
