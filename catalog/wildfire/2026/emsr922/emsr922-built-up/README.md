# EMSR922 Wildfire in Montenegro and Bosnia and Herzegovina: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR922](https://mapping.emergency.copernicus.eu/activations/EMSR922/), Wildfire in Montenegro and Bosnia and Herzegovina (Wildfire, Bosnia and Herzegovina, Montenegro): 49 features from 3 product package(s), AOI 02 Gjerana, 04 Klopot Momce i Krzanja. Rows by `damage_gra`: Possibly damaged (48), Damaged (1). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR922. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR922] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr922-built-up.parquet` (GeoParquet), `emsr922-built-up.pmtiles` (tiles, layer `emsr922-built-up`), `styles/default.json`.

## Columns

33 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (49) |
| `product_type` | `GRA` (49) |
| `notation` | `Building point` (49) |
| `det_method` | `Not Applicable` (47), `Photo-interpretation` (2) |
| `damage_gra` | `Possibly damaged` (48), `Damaged` (1) |
| `obj_type` | `995-Unclassified` (49) |
| `info` | `997-Not Applicable` (49) |
| `dmg_src_name` | `Legion` (49) |
| `or_src_name` | `Open Street Map` (49) |

## Provenance

From the EMS Rapid Mapping API record of EMSR922 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR922_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR922_AOI04_GRA_MONIT01_v1.zip`: AOI 04, Grading, monitoring 1, version 1
- `EMSR922_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr922/emsr922-built-up/collection.json).
