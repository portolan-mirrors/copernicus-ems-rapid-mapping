# EMSR799 Flood in Bolivia: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`notAnalysedA`, `imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR799](https://mapping.emergency.copernicus.eu/activations/EMSR799/), Flood in Bolivia (Flood, Bolivia): 64 features from 7 product package(s), AOI 02 Rio Desaguadero, 03 Rio Mamore, 04 Toledo. Rows by `source_layer`: notAnalysedA (44), imageFootprintA (13), areaOfInterestA (7). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR799. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR799] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr799-analysis-extent.parquet` (GeoParquet), `emsr799-analysis-extent.pmtiles` (tiles, layer `emsr799-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `notAnalysedA` (44), `imageFootprintA` (13), `areaOfInterestA` (7) |
| `product_type` | `GRA` (48), `DEL` (9), `FEP` (7) |
| `obj_type` | `Not Analysed` (44), `Image Footprint` (13), `<null>` (7) |
| `or_src_name` | `Pleiades-1A-1B` (46), `<null>` (7), `Sentinel-2` (6), `Sentinel-1` (3) |

## Provenance

From the EMS Rapid Mapping API record of EMSR799 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR799_AOI02_DEL_PRODUCT_v1.zip`: AOI 02, Delineation, first product, version 1
- `EMSR799_AOI02_FEP_PRODUCT_v1.zip`: AOI 02, First Estimate, first product, version 1
- `EMSR799_AOI03_DEL_PRODUCT_v1.zip`: AOI 03, Delineation, first product, version 1
- `EMSR799_AOI03_FEP_PRODUCT_v1.zip`: AOI 03, First Estimate, first product, version 1
- `EMSR799_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR799_AOI04_DEL_PRODUCT_v1.zip`: AOI 04, Delineation, first product, version 1
- `EMSR799_AOI04_FEP_PRODUCT_v1.zip`: AOI 04, First Estimate, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr799/emsr799-analysis-extent/collection.json).
