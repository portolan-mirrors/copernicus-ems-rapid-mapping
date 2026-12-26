# EMSR799 Flood in Bolivia: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR799](https://mapping.emergency.copernicus.eu/activations/EMSR799/), Flood in Bolivia (Flood, Bolivia; event 2025-04-04, activated 2025-04-11): 333 features from 1 product package(s), AOI 03 Rio Mamore. Rows by `damage_gra`: Damaged (278), Possibly damaged (49), Destroyed (6). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR799. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR799] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr799-built-up.parquet` (GeoParquet), `emsr799-built-up.pmtiles` (tiles, layer `emsr799-built-up`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (333) |
| `product_type` | `GRA` (333) |
| `notation` | `Building point` (333) |
| `det_method` | `Photo-interpretation` (333) |
| `damage_gra` | `Damaged` (278), `Possibly damaged` (49), `Destroyed` (6) |
| `obj_type` | `11-Residential Buildings` (333) |
| `info` | `997-Not Applicable` (333) |
| `dmg_src_name` | `Pleiades-1A-1B` (333) |
| `or_src_name` | `Pleiades-1A-1B` (257), `WorldView-3` (51), `Open Street Map` (25) |

## Provenance

From the EMS Rapid Mapping API record of EMSR799 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr799/emsr799-built-up/collection.json).
