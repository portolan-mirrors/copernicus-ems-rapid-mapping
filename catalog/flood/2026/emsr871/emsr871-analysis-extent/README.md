# EMSR871 Flood in Abruzzo, Molise and Basilicata regions, Italy: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR871](https://mapping.emergency.copernicus.eu/activations/EMSR871/), Flood in Abruzzo, Molise and Basilicata regions, Italy (Flood, Italy): 33 features from 11 product package(s), AOI 01 Romualdi, 02 Montero di Bisaccia, 03 San Paolo di Civitate, 04 Pisticci. Rows by `source_layer`: imageFootprintA (22), areaOfInterestA (11). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR871. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR871] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr871-analysis-extent.parquet` (GeoParquet), `emsr871-analysis-extent.pmtiles` (tiles, layer `emsr871-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (22), `areaOfInterestA` (11) |
| `product_type` | `DEL` (22), `GRA` (7), `FEP` (4) |
| `obj_type` | `Image Footprint` (21), `<null>` (11), `Not Analysed - No data` (1) |
| `or_src_name` | `<null>` (11), `Sentinel-1` (9), `Sentinel-2` (8), `TerraSAR-X` (1) |

## Provenance

From the EMS Rapid Mapping API record of EMSR871 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR871_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR871_AOI01_DEL_PRODUCT_v2.zip`: AOI 01, Delineation, first product, version 2
- `EMSR871_AOI01_FEP_PRODUCT_v1.zip`: AOI 01, First Estimate, first product, version 1
- `EMSR871_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR871_AOI02_DEL_PRODUCT_v2.zip`: AOI 02, Delineation, first product, version 2
- `EMSR871_AOI02_FEP_PRODUCT_v2.zip`: AOI 02, First Estimate, first product, version 2
- `EMSR871_AOI03_DEL_MONIT01_v1.zip`: AOI 03, Delineation, monitoring 1, version 1
- `EMSR871_AOI03_DEL_PRODUCT_v1.zip`: AOI 03, Delineation, first product, version 1
- `EMSR871_AOI04_DEL_MONIT01_v1.zip`: AOI 04, Delineation, monitoring 1, version 1
- `EMSR871_AOI04_DEL_PRODUCT_v1.zip`: AOI 04, Delineation, first product, version 1
- `EMSR871_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr871/emsr871-analysis-extent/collection.json).
