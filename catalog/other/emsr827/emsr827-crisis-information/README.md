# EMSR827 Public Event in Bavaria, Germany: ancillary crisis information

The ancillary crisis information layers (`ancillaryCrisisInfoA`, `ancillaryCrisisInfoP`) of the Copernicus EMS Rapid Mapping activation [EMSR827](https://mapping.emergency.copernicus.eu/activations/EMSR827/), Public Event in Bavaria, Germany (Other, Germany): 6,491 features from 6 product package(s), AOI 01 Sinbronn. Rows by `obj_desc`: Shelter (4,626), Temporary camp (1,835), Physical closure (30). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR827. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR827] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr827-crisis-information.parquet` (GeoParquet), `emsr827-crisis-information.pmtiles` (tiles, layer `emsr827-crisis-information`), `styles/default.json`.

## Columns

29 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `obj_desc`, `elem_count`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `ancillaryCrisisInfoA` (3,246), `ancillaryCrisisInfoP` (3,245) |
| `product_type` | `GRA` (6,491) |
| `obj_desc` | `Shelter` (4,626), `Temporary camp` (1,835), `Physical closure` (30) |
| `notation` | `Not Applicable` (6,491) |
| `det_method` | `Photo-interpretation` (6,491) |
| `obj_type` | `Logistic Cluster` (4,626), `Camp` (1,835), `Physical Barrier` (30) |
| `dmg_src_name` | `Pleiades Neo` (2,745), `WorldView-3` (1,264), `WorldView-2` (1,263), `Legion` (1,219) |
| `or_src_name` | `Pleiades Neo` (2,745), `WorldView-3` (1,264), `WorldView-2` (1,263), `Legion` (1,219) |

## Provenance

From the EMS Rapid Mapping API record of EMSR827 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

- `EMSR827_AOI01_GRA_MONIT01_v1.zip`: AOI 01, Grading, monitoring 1, version 1
- `EMSR827_AOI01_GRA_MONIT02_v1.zip`: AOI 01, Grading, monitoring 2, version 1
- `EMSR827_AOI01_GRA_MONIT03_v1.zip`: AOI 01, Grading, monitoring 3, version 1
- `EMSR827_AOI01_GRA_MONIT04_v1.zip`: AOI 01, Grading, monitoring 4, version 1
- `EMSR827_AOI01_GRA_MONIT05_v1.zip`: AOI 01, Grading, monitoring 5, version 1
- `EMSR827_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/other/emsr827/emsr827-crisis-information/collection.json).
