# EMSR751 Mass movement in Campania Region, Italy: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR751](https://mapping.emergency.copernicus.eu/activations/EMSR751/), Mass movement in Campania Region, Italy (Mass movement, Italy): 1,564 features from 2 product package(s), AOI 01 San Felice a Cancello. Rows by `source_layer`: builtUpP (1,564). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR751. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR751] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr751-built-up.parquet` (GeoParquet), `emsr751-built-up.pmtiles` (tiles, layer `emsr751-built-up`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `damage_gra`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (1,564) |
| `product_type` | `REF` (1,542), `GRA` (22) |
| `notation` | `Building point` (1,564) |
| `det_method` | `Photo-interpretation` (1,564) |
| `damage_gra` | `<null>` (1,542), `Possibly damaged` (20), `Damaged` (2) |
| `obj_type` | `995-Unclassified` (1,026), `11-Residential Buildings` (523), `12-Non-residential Buildings` (15) |
| `info` | `997-Not Applicable` (1,549), `127-Other non-residential buildings` (5), `1274-Other buildings not elsewhere classified` (4), `1280-Cemetery` (2) |
| `dmg_src_name` | `Not Applicable` (1,542), `Pleiades-1A-1B` (22) |
| `or_src_name` | `Open Street Map` (919), `Pleiades Neo` (633), `WorldView-3` (12) |

## Provenance

From the EMS Rapid Mapping API record of EMSR751 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

- `EMSR751_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR751_AOI01_REF_PRODUCT_v1.zip`: AOI 01, Reference, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/mass-movement/emsr751/emsr751-built-up/collection.json).
