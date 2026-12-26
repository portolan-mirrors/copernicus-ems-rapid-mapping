# EMSR836 Wildfires in Montenegro: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR836](https://mapping.emergency.copernicus.eu/activations/EMSR836/), Wildfires in Montenegro (Wildfire, Montenegro): 349 features from 2 product package(s), AOI 01 Podgorica Region, 04 Danilovgrad North. Rows by `damage_gra`: Possibly damaged (151), Damaged (105), Destroyed (93). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR836. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR836] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr836-built-up.parquet` (GeoParquet), `emsr836-built-up.pmtiles` (tiles, layer `emsr836-built-up`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (349) |
| `product_type` | `GRA` (349) |
| `notation` | `Building point` (349) |
| `det_method` | `Photo-interpretation` (349) |
| `damage_gra` | `Possibly damaged` (151), `Damaged` (105), `Destroyed` (93) |
| `obj_type` | `11-Residential Buildings` (334), `12-Non-residential Buildings` (8), `995-Unclassified` (7) |
| `info` | `997-Not Applicable` (341), `127-Other non-residential buildings` (3), `1251-Industrial buildings` (3), `1280-Cemetery` (2) |
| `dmg_src_name` | `SPOT-6-7` (349) |
| `or_src_name` | `Sentinel-2` (342), `Open Street Map` (6), `SPOT-6-7` (1) |

## Provenance

From the EMS Rapid Mapping API record of EMSR836 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR836_AOI01_GRA_PRODUCT_v2.zip`: AOI 01, Grading, first product, version 2
- `EMSR836_AOI04_GRA_PRODUCT_v2.zip`: AOI 04, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr836/emsr836-built-up/collection.json).
