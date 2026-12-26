# EMSR877 Public Event in Burgenland, Austria: ancillary crisis information

The ancillary crisis information layers (`ancillaryCrisisInfoP`, `ancillaryCrisisInfoA`) of the Copernicus EMS Rapid Mapping activation [EMSR877](https://mapping.emergency.copernicus.eu/activations/EMSR877/), Public Event in Burgenland, Austria (Other, Austria): 2,374 features from 6 product package(s), AOI 01 Pannonia Fields II. Rows by `obj_desc`: Shelter (2,103), Temporary camp (230), Physical closure (41). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR877. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR877] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr877-crisis-information.parquet` (GeoParquet), `emsr877-crisis-information.pmtiles` (tiles, layer `emsr877-crisis-information`), `styles/default.json`.

## Columns

29 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `obj_desc`, `elem_count`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `ancillaryCrisisInfoP` (1,231), `ancillaryCrisisInfoA` (1,143) |
| `product_type` | `GRA` (2,374) |
| `obj_desc` | `Shelter` (2,103), `Temporary camp` (230), `Physical closure` (41) |
| `notation` | `Not Applicable` (2,374) |
| `det_method` | `Photo-interpretation` (2,374) |
| `obj_type` | `Logistic Cluster` (2,103), `Camp` (230), `Physical Barrier` (41) |
| `dmg_src_name` | `Pleiades Neo` (2,374) |
| `or_src_name` | `Pleiades Neo` (2,374) |

## Provenance

From the EMS Rapid Mapping API record of EMSR877 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

- `EMSR877_AOI01_GRA_MONIT01_v2.zip`: AOI 01, Grading, monitoring 1, version 2
- `EMSR877_AOI01_GRA_MONIT02_v2.zip`: AOI 01, Grading, monitoring 2, version 2
- `EMSR877_AOI01_GRA_MONIT03_v1.zip`: AOI 01, Grading, monitoring 3, version 1
- `EMSR877_AOI01_GRA_MONIT04_v1.zip`: AOI 01, Grading, monitoring 4, version 1
- `EMSR877_AOI01_GRA_MONIT05_v2.zip`: AOI 01, Grading, monitoring 5, version 2
- `EMSR877_AOI01_GRA_PRODUCT_v2.zip`: AOI 01, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/other/emsr877/emsr877-crisis-information/collection.json).
