# EMSR782 Earthquake in Vanuatu: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR782](https://mapping.emergency.copernicus.eu/activations/EMSR782/), Earthquake in Vanuatu (Earthquake, Vanuatu): 634 features from 3 product package(s), AOI 01 Port Vila, 03 Rentapao, 05 Eton. Rows by `damage_gra`: Possibly damaged (346), Damaged (237), Destroyed (51). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR782. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR782] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr782-built-up.parquet` (GeoParquet), `emsr782-built-up.pmtiles` (tiles, layer `emsr782-built-up`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (634) |
| `product_type` | `GRA` (634) |
| `notation` | `Building point` (634) |
| `det_method` | `Photo-interpretation` (631), `Not Applicable` (3) |
| `damage_gra` | `Possibly damaged` (346), `Damaged` (237), `Destroyed` (51) |
| `obj_type` | `995-Unclassified` (358), `12-Non-residential Buildings` (185), `11-Residential Buildings` (91) |
| `info` | `997-Not Applicable` (449), `1274-Other buildings not elsewhere classified` (153), `127-Other non-residential buildings` (31), `1271-Non-residential farm buildings` (1) |
| `dmg_src_name` | `Pleiades Neo` (609), `Pleiades-1A-1B` (25) |
| `or_src_name` | `Open Street Map` (416), `ESRI World Imagery` (158), `Pleiades Neo` (60) |

## Provenance

From the EMS Rapid Mapping API record of EMSR782 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

- `EMSR782_AOI01_GRA_PRODUCT_v2.zip`: AOI 01, Grading, first product, version 2
- `EMSR782_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR782_AOI05_GRA_PRODUCT_v1.zip`: AOI 05, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr782/emsr782-built-up/collection.json).
