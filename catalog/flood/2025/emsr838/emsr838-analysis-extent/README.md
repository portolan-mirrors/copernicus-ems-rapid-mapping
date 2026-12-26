# EMSR838 Flood in Pakistan: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`notAnalysedA`, `imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR838](https://mapping.emergency.copernicus.eu/activations/EMSR838/), Flood in Pakistan (Flood, Pakistan): 256 features from 21 product package(s), AOI 01 Rasoo Nagar, 02 Sharaqpur, 03 Pir Khalis, 04 Najabat, 05 Trimmu, 07 Sahuka, 08 Vanike, 10 Daggar, 11 Wakeel Abad. Rows by `source_layer`: notAnalysedA (165), imageFootprintA (70), areaOfInterestA (21). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR838. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR838] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr838-analysis-extent.parquet` (GeoParquet), `emsr838-analysis-extent.pmtiles` (tiles, layer `emsr838-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `notAnalysedA` (165), `imageFootprintA` (70), `areaOfInterestA` (21) |
| `product_type` | `GRA` (172), `DEL` (84) |
| `obj_type` | `Not Analysed` (165), `Image Footprint` (49), `Not Analysed - No data` (21), `<null>` (21) |
| `or_src_name` | `Pleiades Neo` (169), `Sentinel-2` (25), `<null>` (21), `ICEYE` (19) |

## Provenance

From the EMS Rapid Mapping API record of EMSR838 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR838_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR838_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR838_AOI02_DEL_MONIT01_v1.zip`: AOI 02, Delineation, monitoring 1, version 1
- `EMSR838_AOI02_DEL_MONIT02_v1.zip`: AOI 02, Delineation, monitoring 2, version 1
- `EMSR838_AOI02_DEL_PRODUCT_v1.zip`: AOI 02, Delineation, first product, version 1
- `EMSR838_AOI03_DEL_MONIT01_v1.zip`: AOI 03, Delineation, monitoring 1, version 1
- `EMSR838_AOI03_DEL_MONIT02_v1.zip`: AOI 03, Delineation, monitoring 2, version 1
- `EMSR838_AOI03_DEL_PRODUCT_v2.zip`: AOI 03, Delineation, first product, version 2
- `EMSR838_AOI04_DEL_MONIT01_v1.zip`: AOI 04, Delineation, monitoring 1, version 1
- `EMSR838_AOI04_DEL_PRODUCT_v1.zip`: AOI 04, Delineation, first product, version 1
- `EMSR838_AOI05_DEL_MONIT01_v1.zip`: AOI 05, Delineation, monitoring 1, version 1
- `EMSR838_AOI05_DEL_MONIT02_v1.zip`: AOI 05, Delineation, monitoring 2, version 1
- `EMSR838_AOI05_DEL_MONIT03_v1.zip`: AOI 05, Delineation, monitoring 3, version 1
- `EMSR838_AOI05_DEL_MONIT04_v1.zip`: AOI 05, Delineation, monitoring 4, version 1
- `EMSR838_AOI05_DEL_PRODUCT_v1.zip`: AOI 05, Delineation, first product, version 1
- `EMSR838_AOI07_DEL_MONIT01_v1.zip`: AOI 07, Delineation, monitoring 1, version 1
- `EMSR838_AOI07_DEL_PRODUCT_v2.zip`: AOI 07, Delineation, first product, version 2
- `EMSR838_AOI08_DEL_MONIT01_v1.zip`: AOI 08, Delineation, monitoring 1, version 1
- `EMSR838_AOI08_DEL_PRODUCT_v1.zip`: AOI 08, Delineation, first product, version 1
- `EMSR838_AOI10_GRA_PRODUCT_v1.zip`: AOI 10, Grading, first product, version 1
- `EMSR838_AOI11_GRA_PRODUCT_v1.zip`: AOI 11, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr838/emsr838-analysis-extent/collection.json).
