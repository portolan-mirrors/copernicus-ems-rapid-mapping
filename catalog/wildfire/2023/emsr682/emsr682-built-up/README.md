# EMSR682 Wildfire in Portbou, Spain: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR682](https://mapping.emergency.copernicus.eu/activations/EMSR682/), Wildfire in Portbou, Spain (Wildfire, Spain; event 2023-08-04, activated 2023-08-05): 26 features from 1 product package(s), AOI 01 Portbou. Rows by `damage_gra`: Possibly damaged (26). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR682. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR682] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr682-built-up.parquet` (GeoParquet), `emsr682-built-up.pmtiles` (tiles, layer `emsr682-built-up`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (26) |
| `product_type` | `GRA` (26) |
| `notation` | `Building point` (26) |
| `det_method` | `Photo-interpretation` (26) |
| `damage_gra` | `Possibly damaged` (26) |
| `obj_type` | `11-Residential Buildings` (15), `12-Non-residential Buildings` (11) |
| `info` | `997-Not Applicable` (15), `127-Other non-residential buildings` (11) |
| `dmg_src_name` | `Pleiades-1A-1B` (26) |
| `or_src_name` | `Open Street Map` (14), `SPOT-6-7` (12) |

## Provenance

From the EMS Rapid Mapping API record of EMSR682 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr682/emsr682-built-up/collection.json).
