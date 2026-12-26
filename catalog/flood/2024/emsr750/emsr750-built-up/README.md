# EMSR750 Flood in Sudan: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR750](https://mapping.emergency.copernicus.eu/activations/EMSR750/), Flood in Sudan (Flood, Sudan): 2,362 features from 5 product package(s), AOI 01 Arbaat Dam, 02 Khor Maluqirm, 03 Eshnik District, 05 Port Sudan. Rows by `damage_gra`: Possibly damaged (1,498), Destroyed (508), Damaged (356). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR750. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR750] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr750-built-up.parquet` (GeoParquet), `emsr750-built-up.pmtiles` (tiles, layer `emsr750-built-up`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (2,362) |
| `product_type` | `GRA` (2,362) |
| `notation` | `Building point` (2,362) |
| `det_method` | `Photo-interpretation` (2,362) |
| `damage_gra` | `Possibly damaged` (1,498), `Destroyed` (508), `Damaged` (356) |
| `obj_type` | `11-Residential Buildings` (2,280), `12-Non-residential Buildings` (82) |
| `info` | `997-Not Applicable` (2,338), `127-Other non-residential buildings` (24) |
| `dmg_src_name` | `Pleiades-1A-1B` (2,362) |
| `or_src_name` | `Open Street Map` (2,204), `Pleiades-1A-1B` (113), `WorldView-3` (45) |

## Provenance

From the EMS Rapid Mapping API record of EMSR750 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR750_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR750_AOI02_GRA_MONIT01_v1.zip`: AOI 02, Grading, monitoring 1, version 1
- `EMSR750_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR750_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR750_AOI05_GRA_PRODUCT_v2.zip`: AOI 05, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr750/emsr750-built-up/collection.json).
