# EMSR717 Wildfires in Mexico: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR717](https://mapping.emergency.copernicus.eu/activations/EMSR717/), Wildfires in Mexico (Wildfire, Mexico): 1,710 features from 24 product package(s), AOI 01 Benito Juarez, 02 La Ciruela. Rows by `source_layer`: imageFootprintA (1,686), areaOfInterestA (24). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR717. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR717] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr717-analysis-extent.parquet` (GeoParquet), `emsr717-analysis-extent.pmtiles` (tiles, layer `emsr717-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (1,686), `areaOfInterestA` (24) |
| `product_type` | `DEL` (1,605), `GRA` (102), `FEP` (3) |
| `obj_type` | `Not Analysed` (1,600), `Image Footprint` (62), `Not Analysed - No data` (24), `<null>` (24) |
| `or_src_name` | `Pleiades Neo` (815), `GeoEye-1` (282), `WorldView-2` (219), `Sentinel-2` (170) |

## Provenance

From the EMS Rapid Mapping API record of EMSR717 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR717_AOI01_DEL_MONIT01_v2.zip`: AOI 01, Delineation, monitoring 1, version 2
- `EMSR717_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR717_AOI01_DEL_MONIT03_v1.zip`: AOI 01, Delineation, monitoring 3, version 1
- `EMSR717_AOI01_DEL_MONIT04_v1.zip`: AOI 01, Delineation, monitoring 4, version 1
- `EMSR717_AOI01_DEL_MONIT05_v1.zip`: AOI 01, Delineation, monitoring 5, version 1
- `EMSR717_AOI01_DEL_MONIT06_v1.zip`: AOI 01, Delineation, monitoring 6, version 1
- `EMSR717_AOI01_DEL_MONIT07_v2.zip`: AOI 01, Delineation, monitoring 7, version 2
- `EMSR717_AOI01_DEL_MONIT08_v1.zip`: AOI 01, Delineation, monitoring 8, version 1
- `EMSR717_AOI01_DEL_MONIT09_v1.zip`: AOI 01, Delineation, monitoring 9, version 1
- `EMSR717_AOI01_DEL_PRODUCT_v2.zip`: AOI 01, Delineation, first product, version 2
- `EMSR717_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR717_AOI02_DEL_MONIT01_v2.zip`: AOI 02, Delineation, monitoring 1, version 2
- `EMSR717_AOI02_DEL_MONIT02_v1.zip`: AOI 02, Delineation, monitoring 2, version 1
- `EMSR717_AOI02_DEL_MONIT03_v1.zip`: AOI 02, Delineation, monitoring 3, version 1
- `EMSR717_AOI02_DEL_MONIT04_v1.zip`: AOI 02, Delineation, monitoring 4, version 1
- `EMSR717_AOI02_DEL_MONIT05_v1.zip`: AOI 02, Delineation, monitoring 5, version 1
- `EMSR717_AOI02_DEL_MONIT06_v1.zip`: AOI 02, Delineation, monitoring 6, version 1
- `EMSR717_AOI02_DEL_MONIT07_v1.zip`: AOI 02, Delineation, monitoring 7, version 1
- `EMSR717_AOI02_DEL_MONIT08_v1.zip`: AOI 02, Delineation, monitoring 8, version 1
- `EMSR717_AOI02_DEL_MONIT09_v1.zip`: AOI 02, Delineation, monitoring 9, version 1
- `EMSR717_AOI02_DEL_MONIT10_v2.zip`: AOI 02, Delineation, monitoring 10, version 2
- `EMSR717_AOI02_DEL_PRODUCT_v2.zip`: AOI 02, Delineation, first product, version 2
- `EMSR717_AOI02_FEP_PRODUCT_v1.zip`: AOI 02, First Estimate, first product, version 1
- `EMSR717_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr717/emsr717-analysis-extent/collection.json).
