# EMSR725 Flood in Sweden: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR725](https://mapping.emergency.copernicus.eu/activations/EMSR725/), Flood in Sweden (Flood, Sweden): 13 features from 5 product package(s), AOI 03 Overtornea, 04 Overkalix. Rows by `source_layer`: imageFootprintA (8), areaOfInterestA (5). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR725. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR725] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr725-analysis-extent.parquet` (GeoParquet), `emsr725-analysis-extent.pmtiles` (tiles, layer `emsr725-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (8), `areaOfInterestA` (5) |
| `product_type` | `DEL` (9), `FEP` (4) |
| `obj_type` | `Image Footprint` (8), `<null>` (5) |
| `or_src_name` | `<null>` (5), `Sentinel-2` (3), `PAZ-1` (2), `Sentinel-1` (2) |

## Provenance

From the EMS Rapid Mapping API record of EMSR725 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR725_AOI03_DEL_PRODUCT_v1.zip`: AOI 03, Delineation, first product, version 1
- `EMSR725_AOI03_FEP_PRODUCT_v1.zip`: AOI 03, First Estimate, first product, version 1
- `EMSR725_AOI04_DEL_MONIT01_v1.zip`: AOI 04, Delineation, monitoring 1, version 1
- `EMSR725_AOI04_DEL_PRODUCT_v1.zip`: AOI 04, Delineation, first product, version 1
- `EMSR725_AOI04_FEP_PRODUCT_v1.zip`: AOI 04, First Estimate, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr725/emsr725-analysis-extent/collection.json).
