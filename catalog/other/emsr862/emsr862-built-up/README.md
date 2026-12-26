# EMSR862 Olympic Winter Games in Italy: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR862](https://mapping.emergency.copernicus.eu/activations/EMSR862/), Olympic Winter Games in Italy (Other, Italy): 5 features from 3 product package(s), AOI 01 Bormio, 03 Lecco, 04 Santa Giulia. Rows by `source_layer`: builtUpP (5). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR862. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR862] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr862-built-up.parquet` (GeoParquet), `emsr862-built-up.pmtiles` (tiles, layer `emsr862-built-up`), `styles/default.json`.

## Columns

30 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (5) |
| `product_type` | `REF` (5) |
| `notation` | `Building point` (3), `Not Applicable` (2) |
| `det_method` | `Photo-interpretation` (3), `Not Applicable` (2) |
| `obj_type` | `12-Non-residential Buildings` (4), `11-Residential Buildings` (1) |
| `info` | `127-Other non-residential buildings` (4), `997-Not Applicable` (1) |
| `dmg_src_name` | `Not Applicable` (5) |
| `or_src_name` | `Legion` (3), `WorldView-3` (2) |

## Provenance

From the EMS Rapid Mapping API record of EMSR862 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

- `EMSR862_AOI01_REF_PRODUCT_v1.zip`: AOI 01, Reference, first product, version 1
- `EMSR862_AOI03_REF_PRODUCT_v1.zip`: AOI 03, Reference, first product, version 1
- `EMSR862_AOI04_REF_PRODUCT_v2.zip`: AOI 04, Reference, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/other/emsr862/emsr862-built-up/collection.json).
