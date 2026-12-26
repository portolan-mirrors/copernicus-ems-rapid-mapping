# EMSR794 Flood in Madrid, Toledo and Guadalajara Provinces, Spain: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR794](https://mapping.emergency.copernicus.eu/activations/EMSR794/), Flood in Madrid, Toledo and Guadalajara Provinces, Spain (Flood, Spain): 22 features from 5 product package(s), AOI 01 Talavera de la Reina, 02 Guadalajara. Rows by `source_layer`: imageFootprintA (17), areaOfInterestA (5). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR794. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR794] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr794-analysis-extent.parquet` (GeoParquet), `emsr794-analysis-extent.pmtiles` (tiles, layer `emsr794-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (17), `areaOfInterestA` (5) |
| `product_type` | `DEL` (16), `FEP` (6) |
| `obj_type` | `Image Footprint` (14), `<null>` (5), `Not Analysed - No data` (3) |
| `or_src_name` | `<null>` (5), `WorldView-3` (4), `Sentinel-1` (3), `PAZ-1` (2) |

## Provenance

From the EMS Rapid Mapping API record of EMSR794 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR794_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR794_AOI01_FEP_PRODUCT_v1.zip`: AOI 01, First Estimate, first product, version 1
- `EMSR794_AOI02_DEL_MONIT01_v1.zip`: AOI 02, Delineation, monitoring 1, version 1
- `EMSR794_AOI02_DEL_PRODUCT_v1.zip`: AOI 02, Delineation, first product, version 1
- `EMSR794_AOI02_FEP_PRODUCT_v1.zip`: AOI 02, First Estimate, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr794/emsr794-analysis-extent/collection.json).
