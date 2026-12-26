# EMSR671 Wildfire in La Palma, Spain: built-up areas and damage

The built-up areas and damage layers (`builtUpA`) of the Copernicus EMS Rapid Mapping activation [EMSR671](https://mapping.emergency.copernicus.eu/activations/EMSR671/), Wildfire in La Palma, Spain (Wildfire, Spain; event 2023-07-15, activated 2023-07-15): 169 features from 1 product package(s), AOI 01 Puntagorda. Rows by `damage_gra`: Damaged (120), Possibly damaged (39), Destroyed (10). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR671. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR671] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr671-built-up.parquet` (GeoParquet), `emsr671-built-up.pmtiles` (tiles, layer `emsr671-built-up`), `styles/default.json`.

## Columns

32 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `real`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpA` (169) |
| `product_type` | `GRA` (169) |
| `notation` | `Building block` (169) |
| `det_method` | `Photo-interpretation` (169) |
| `damage_gra` | `Damaged` (120), `Possibly damaged` (39), `Destroyed` (10) |
| `obj_type` | `11-Residential Buildings` (169) |
| `info` | `997-Not Applicable` (169) |
| `dmg_src_name` | `Pleiades-1A-1B` (169) |
| `or_src_name` | `Pleiades-1A-1B` (162), `Open Street Map` (7) |

## Provenance

From the EMS Rapid Mapping API record of EMSR671 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr671/emsr671-built-up/collection.json).
