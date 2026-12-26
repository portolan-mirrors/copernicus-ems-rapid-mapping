# EMSR905 Wildfires in Plana Baixa, Spain: built-up areas and damage

The built-up areas and damage layers (`builtUpA`) of the Copernicus EMS Rapid Mapping activation [EMSR905](https://mapping.emergency.copernicus.eu/activations/EMSR905/), Wildfires in Plana Baixa, Spain (Wildfire, Spain; event 2026-07-25, activated 2026-07-26): 80 features from 1 product package(s), AOI 01 Artana. Rows by `damage_gra`: Possibly damaged (80). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR905. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR905] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr905-built-up.parquet` (GeoParquet), `emsr905-built-up.pmtiles` (tiles, layer `emsr905-built-up`), `styles/default.json`.

## Columns

34 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `real`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpA` (80) |
| `product_type` | `GRA` (80) |
| `notation` | `Building block` (80) |
| `det_method` | `Photo-interpretation` (80) |
| `damage_gra` | `Possibly damaged` (80) |
| `obj_type` | `11-Residential Buildings` (78), `12-Non-residential Buildings` (2) |
| `info` | `997-Not Applicable` (78), `127-Other non-residential buildings` (2) |
| `dmg_src_name` | `Legion` (80) |
| `or_src_name` | `Open Street Map` (80) |

## Provenance

From the EMS Rapid Mapping API record of EMSR905 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr905/emsr905-built-up/collection.json).
