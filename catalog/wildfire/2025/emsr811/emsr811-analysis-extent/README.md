# EMSR811 Wildfire in Latakia, Syria: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`notAnalysedA`, `imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR811](https://mapping.emergency.copernicus.eu/activations/EMSR811/), Wildfire in Latakia, Syria (Wildfire, Syria): 9,836 features from 9 product package(s), AOI 01 Turkmen Mountain. Rows by `source_layer`: notAnalysedA (9,803), imageFootprintA (24), areaOfInterestA (9). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR811. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR811] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr811-analysis-extent.parquet` (GeoParquet), `emsr811-analysis-extent.pmtiles` (tiles, layer `emsr811-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `notAnalysedA` (9,803), `imageFootprintA` (24), `areaOfInterestA` (9) |
| `product_type` | `DEL` (9,830), `GRA` (6) |
| `obj_type` | `Not Analysed` (9,803), `Image Footprint` (21), `<null>` (9), `Not Analysed - No data` (3) |
| `or_src_name` | `SPOT-6-7` (5,324), `GeoEye-1` (4,320), `Pleiades-1A-1B` (170), `<null>` (9) |

## Provenance

From the EMS Rapid Mapping API record of EMSR811 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR811_AOI01_DEL_MONIT01_v2.zip`: AOI 01, Delineation, monitoring 1, version 2
- `EMSR811_AOI01_DEL_MONIT02_v2.zip`: AOI 01, Delineation, monitoring 2, version 2
- `EMSR811_AOI01_DEL_MONIT03_v2.zip`: AOI 01, Delineation, monitoring 3, version 2
- `EMSR811_AOI01_DEL_MONIT04_v2.zip`: AOI 01, Delineation, monitoring 4, version 2
- `EMSR811_AOI01_DEL_MONIT05_v2.zip`: AOI 01, Delineation, monitoring 5, version 2
- `EMSR811_AOI01_DEL_MONIT06_v1.zip`: AOI 01, Delineation, monitoring 6, version 1
- `EMSR811_AOI01_DEL_MONIT07_v1.zip`: AOI 01, Delineation, monitoring 7, version 1
- `EMSR811_AOI01_DEL_PRODUCT_v2.zip`: AOI 01, Delineation, first product, version 2
- `EMSR811_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr811/emsr811-analysis-extent/collection.json).
