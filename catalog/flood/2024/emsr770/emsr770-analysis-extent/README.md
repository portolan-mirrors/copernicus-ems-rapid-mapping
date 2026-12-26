# EMSR770 Flood in Bosnia and Herzegovina: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR770](https://mapping.emergency.copernicus.eu/activations/EMSR770/), Flood in Bosnia and Herzegovina (Flood, Bosnia and Herzegovina): 64 features from 6 product package(s), AOI 01 Konjic, 02 Jablanica, 03 Bakovici. Rows by `source_layer`: imageFootprintA (58), areaOfInterestA (6). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR770. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR770] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr770-analysis-extent.parquet` (GeoParquet), `emsr770-analysis-extent.pmtiles` (tiles, layer `emsr770-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (58), `areaOfInterestA` (6) |
| `product_type` | `GRA` (37), `DEL` (27) |
| `obj_type` | `Not Analysed` (38), `Image Footprint` (17), `<null>` (6), `Not Analysed - No data` (3) |
| `or_src_name` | `SPOT-6-7` (26), `Pleiades-1A-1B` (25), `<null>` (6), `WorldView-1` (4) |

## Provenance

From the EMS Rapid Mapping API record of EMSR770 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR770_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR770_AOI01_GRA_PRODUCT_v2.zip`: AOI 01, Grading, first product, version 2
- `EMSR770_AOI02_GRA_MONIT01_v1.zip`: AOI 02, Grading, monitoring 1, version 1
- `EMSR770_AOI02_GRA_MONIT02_v2.zip`: AOI 02, Grading, monitoring 2, version 2
- `EMSR770_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR770_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr770/emsr770-analysis-extent/collection.json).
