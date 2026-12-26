# EMSR803 Public event in Austria: ancillary crisis information

The ancillary crisis information layers (`ancillaryCrisisInfoA`, `ancillaryCrisisInfoP`) of the Copernicus EMS Rapid Mapping activation [EMSR803](https://mapping.emergency.copernicus.eu/activations/EMSR803/), Public event in Austria (Other, Austria): 1,119 features from 4 product package(s), AOI 01 Pannonia Fields II. Rows by `obj_desc`: Shelter (827), Temporary camp (276), Physical closure (16). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR803. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR803] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr803-crisis-information.parquet` (GeoParquet), `emsr803-crisis-information.pmtiles` (tiles, layer `emsr803-crisis-information`), `styles/default.json`.

## Columns

28 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `obj_desc`, `elem_count`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `ancillaryCrisisInfoA` (869), `ancillaryCrisisInfoP` (250) |
| `product_type` | `DEL` (1,119) |
| `obj_desc` | `Shelter` (827), `Temporary camp` (276), `Physical closure` (16) |
| `notation` | `Not Applicable` (1,119) |
| `det_method` | `Photo-interpretation` (1,119) |
| `obj_type` | `Logistic Cluster` (827), `Camp` (276), `Physical Barrier` (16) |
| `dmg_src_name` | `Pleiades-1A-1B` (617), `WorldView-3` (288), `Pleiades Neo` (214) |
| `or_src_name` | `Pleiades-1A-1B` (617), `WorldView-3` (288), `Pleiades Neo` (214) |

## Provenance

From the EMS Rapid Mapping API record of EMSR803 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

- `EMSR803_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR803_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR803_AOI01_DEL_MONIT03_v1.zip`: AOI 01, Delineation, monitoring 3, version 1
- `EMSR803_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/other/emsr803/emsr803-crisis-information/collection.json).
