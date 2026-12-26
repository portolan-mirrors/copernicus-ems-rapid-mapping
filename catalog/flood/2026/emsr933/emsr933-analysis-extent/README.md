# EMSR933 Flood in Crete, Greece: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`notAnalysedA`, `imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR933](https://mapping.emergency.copernicus.eu/activations/EMSR933/), Flood in Crete, Greece (Flood, Greece): 393 features from 7 product package(s), AOI 01 Kastelli, 03 Tzermiado, 04 Agios Ioannis, 06 Agios Nikolaos, 07 Omalos. Rows by `source_layer`: notAnalysedA (370), imageFootprintA (16), areaOfInterestA (7). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR933. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR933] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr933-analysis-extent.parquet` (GeoParquet), `emsr933-analysis-extent.pmtiles` (tiles, layer `emsr933-analysis-extent`), `styles/default.json`.

## Columns

24 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `notAnalysedA` (370), `imageFootprintA` (16), `areaOfInterestA` (7) |
| `product_type` | `DEL` (390), `GRA` (3) |
| `obj_type` | `Not Analysed` (370), `Image Footprint` (14), `<null>` (7), `Not Analysed - No data` (2) |
| `or_src_name` | `Legion` (375), `<null>` (7), `ESRI World Imagery` (3), `PlanetScope` (2) |

## Provenance

From the EMS Rapid Mapping API record of EMSR933 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR933_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR933_AOI03_DEL_MONIT02_v1.zip`: AOI 03, Delineation, monitoring 2, version 1
- `EMSR933_AOI03_DEL_PRODUCT_v1.zip`: AOI 03, Delineation, first product, version 1
- `EMSR933_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR933_AOI04_DEL_MONIT01_v1.zip`: AOI 04, Delineation, monitoring 1, version 1
- `EMSR933_AOI06_DEL_MONIT01_v1.zip`: AOI 06, Delineation, monitoring 1, version 1
- `EMSR933_AOI07_DEL_MONIT01_v1.zip`: AOI 07, Delineation, monitoring 1, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr933/emsr933-analysis-extent/collection.json).
