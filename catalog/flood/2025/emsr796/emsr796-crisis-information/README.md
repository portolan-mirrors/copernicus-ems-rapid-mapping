# EMSR796 Flood In Ecuador: ancillary crisis information

The ancillary crisis information layers (`ancillaryCrisisInfoP`) of the Copernicus EMS Rapid Mapping activation [EMSR796](https://mapping.emergency.copernicus.eu/activations/EMSR796/), Flood In Ecuador (Flood, Ecuador): 75 features from 8 product package(s), AOI 01 Celica, 03 San Roque, 04 Chaguarpamba, 05 Balsas, 07 Olmedo. Rows by `obj_desc`: Blocked road / interruption (75). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR796. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR796] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr796-crisis-information.parquet` (GeoParquet), `emsr796-crisis-information.pmtiles` (tiles, layer `emsr796-crisis-information`), `styles/default.json`.

## Columns

29 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `obj_desc`, `elem_count`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `ancillaryCrisisInfoP` (75) |
| `product_type` | `GRA` (68), `DEL` (7) |
| `obj_desc` | `Blocked road / interruption` (75) |
| `notation` | `Not Applicable` (75) |
| `det_method` | `Photo-interpretation` (75) |
| `obj_type` | `Physical Barrier` (75) |
| `dmg_src_name` | `Pleiades Neo` (69), `WorldView-3` (6) |
| `or_src_name` | `Pleiades Neo` (69), `WorldView-3` (6) |

## Provenance

From the EMS Rapid Mapping API record of EMSR796 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR796_AOI01_GRA_MONIT01_v1.zip`: AOI 01, Grading, monitoring 1, version 1
- `EMSR796_AOI01_GRA_MONIT02_v1.zip`: AOI 01, Grading, monitoring 2, version 1
- `EMSR796_AOI03_GRA_MONIT01_v2.zip`: AOI 03, Grading, monitoring 1, version 2
- `EMSR796_AOI03_GRA_MONIT02_v1.zip`: AOI 03, Grading, monitoring 2, version 1
- `EMSR796_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR796_AOI05_DEL_PRODUCT_v1.zip`: AOI 05, Delineation, first product, version 1
- `EMSR796_AOI05_GRA_PRODUCT_v1.zip`: AOI 05, Grading, first product, version 1
- `EMSR796_AOI07_GRA_MONIT01_v1.zip`: AOI 07, Grading, monitoring 1, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr796/emsr796-crisis-information/collection.json).
