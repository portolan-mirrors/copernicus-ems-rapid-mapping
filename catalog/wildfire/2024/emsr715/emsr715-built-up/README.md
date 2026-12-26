# EMSR715 Wildfire in Valparaiso region, Chile: built-up areas and damage

The built-up areas and damage layers (`builtUpA`) of the Copernicus EMS Rapid Mapping activation [EMSR715](https://mapping.emergency.copernicus.eu/activations/EMSR715/), Wildfire in Valparaiso region, Chile (Wildfire, Chile): 413 features from 2 product package(s), AOI 01 Valparaiso, 02 Santa Cruz. Rows by `damage_gra`: Possibly damaged (230), Damaged (182), Destroyed (1). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR715. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR715] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr715-built-up.parquet` (GeoParquet), `emsr715-built-up.pmtiles` (tiles, layer `emsr715-built-up`), `styles/default.json`.

## Columns

32 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `real`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpA` (413) |
| `product_type` | `GRA` (413) |
| `notation` | `Building block` (409), `Built up area` (4) |
| `det_method` | `Photo-interpretation` (413) |
| `damage_gra` | `Possibly damaged` (230), `Damaged` (182), `Destroyed` (1) |
| `obj_type` | `11-Residential Buildings` (380), `12-Non-residential Buildings` (33) |
| `info` | `997-Not Applicable` (380), `1251-Industrial buildings` (22), `1263-School, university and research buildings` (8), `127-Other non-residential buildings` (3) |
| `dmg_src_name` | `WorldView-2` (409), `Sentinel-2` (4) |
| `or_src_name` | `Open Street Map` (326), `Sentinel-2` (87) |

## Provenance

From the EMS Rapid Mapping API record of EMSR715 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR715_AOI01_GRA_PRODUCT_v3.zip`: AOI 01, Grading, first product, version 3
- `EMSR715_AOI02_GRA_PRODUCT_v2.zip`: AOI 02, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr715/emsr715-built-up/collection.json).
