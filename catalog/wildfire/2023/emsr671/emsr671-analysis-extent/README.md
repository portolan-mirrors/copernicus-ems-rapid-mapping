# EMSR671 Wildfire in La Palma, Spain: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR671](https://mapping.emergency.copernicus.eu/activations/EMSR671/), Wildfire in La Palma, Spain (Wildfire, Spain): 26 features from 4 product package(s), AOI 01 Puntagorda. Rows by `source_layer`: imageFootprintA (22), areaOfInterestA (4). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR671. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR671] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr671-analysis-extent.parquet` (GeoParquet), `emsr671-analysis-extent.pmtiles` (tiles, layer `emsr671-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (22), `areaOfInterestA` (4) |
| `product_type` | `DEL` (19), `GRA` (5), `FEP` (2) |
| `obj_type` | `Not Analysed` (15), `Image Footprint` (7), `<null>` (4) |
| `or_src_name` | `Pleiades-1A-1B` (18), `<null>` (4), `Sentinel-2` (2), `Sentinel-3` (1) |

## Provenance

From the EMS Rapid Mapping API record of EMSR671 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR671_AOI01_DEL_MONIT01_v2.zip`: AOI 01, Delineation, monitoring 1, version 2
- `EMSR671_AOI01_DEL_PRODUCT_v2.zip`: AOI 01, Delineation, first product, version 2
- `EMSR671_AOI01_FEP_PRODUCT_v1.zip`: AOI 01, First Estimate, first product, version 1
- `EMSR671_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr671/emsr671-analysis-extent/collection.json).
