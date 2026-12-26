# EMSR814 Earthquake in Guatemala: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR814](https://mapping.emergency.copernicus.eu/activations/EMSR814/), Earthquake in Guatemala (Earthquake, Guatemala): 14 features from 5 product package(s), AOI 03 Santa maria de Jesus, 12 Palin, 15 Santa maria de Jesus East. Rows by `damage_gra`: Possibly damaged (13), Destroyed (1). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR814. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR814] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr814-built-up.parquet` (GeoParquet), `emsr814-built-up.pmtiles` (tiles, layer `emsr814-built-up`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (14) |
| `product_type` | `GRA` (14) |
| `notation` | `Building point` (14) |
| `det_method` | `Photo-interpretation` (14) |
| `damage_gra` | `Possibly damaged` (13), `Destroyed` (1) |
| `obj_type` | `12-Non-residential Buildings` (13), `11-Residential Buildings` (1) |
| `info` | `127-Other non-residential buildings` (12), `1272-Buildings used as places of worship and for religious activities` (1), `997-Not Applicable` (1) |
| `dmg_src_name` | `Pleiades Neo` (12), `Pleiades-1A-1B` (1), `WorldView-2` (1) |
| `or_src_name` | `Pleiades-1A-1B` (12), `Open Street Map` (1), `ESRI World Imagery` (1) |

## Provenance

From the EMS Rapid Mapping API record of EMSR814 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

- `EMSR814_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR814_AOI12_GRA_MONIT01_v1.zip`: AOI 12, Grading, monitoring 1, version 1
- `EMSR814_AOI12_GRA_MONIT02_v1.zip`: AOI 12, Grading, monitoring 2, version 1
- `EMSR814_AOI12_GRA_PRODUCT_v2.zip`: AOI 12, Grading, first product, version 2
- `EMSR814_AOI15_GRA_PRODUCT_v1.zip`: AOI 15, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr814/emsr814-built-up/collection.json).
