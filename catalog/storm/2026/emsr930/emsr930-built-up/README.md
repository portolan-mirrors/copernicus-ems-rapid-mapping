# EMSR930 Storm in Basilicata, Italy.: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR930](https://mapping.emergency.copernicus.eu/activations/EMSR930/), Storm in Basilicata, Italy. (Storm, Italy): 404 features from 3 product package(s), AOI 01 Policoro, 02 Scanzano Jonico. Rows by `damage_gra`: Damaged (352), Possibly damaged (37), Destroyed (15). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR930. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR930] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr930-built-up.parquet` (GeoParquet), `emsr930-built-up.pmtiles` (tiles, layer `emsr930-built-up`), `styles/default.json`.

## Columns

33 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (404) |
| `product_type` | `GRA` (404) |
| `notation` | `Building point` (404) |
| `det_method` | `Photo-interpretation` (404) |
| `damage_gra` | `Damaged` (352), `Possibly damaged` (37), `Destroyed` (15) |
| `obj_type` | `12-Non-residential Buildings` (404) |
| `info` | `1271-Non-residential farm buildings` (403), `1265-Sports halls` (1) |
| `dmg_src_name` | `WorldView-3` (229), `Legion` (175) |
| `or_src_name` | `Pleiades-1A-1B` (358), `Legion` (46) |

## Provenance

From the EMS Rapid Mapping API record of EMSR930 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR930_AOI01_GRA_MONIT01_v1.zip`: AOI 01, Grading, monitoring 1, version 1
- `EMSR930_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR930_AOI02_GRA_PRODUCT_v2.zip`: AOI 02, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2026/emsr930/emsr930-built-up/collection.json).
