# EMSR743 Wildfire in Central Greece, Greece: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR743](https://mapping.emergency.copernicus.eu/activations/EMSR743/), Wildfire in Central Greece, Greece (Wildfire, Greece; event 2024-07-29, activated 2024-07-30): 55 features from 1 product package(s), AOI 01 Petries. Rows by `damage_gra`: Possibly damaged (55). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR743. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR743] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr743-built-up.parquet` (GeoParquet), `emsr743-built-up.pmtiles` (tiles, layer `emsr743-built-up`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (55) |
| `product_type` | `GRA` (55) |
| `notation` | `Building point` (55) |
| `det_method` | `Photo-interpretation` (53), `Not Applicable` (2) |
| `damage_gra` | `Possibly damaged` (55) |
| `obj_type` | `11-Residential Buildings` (31), `12-Non-residential Buildings` (24) |
| `info` | `997-Not Applicable` (31), `1271-Non-residential farm buildings` (15), `127-Other non-residential buildings` (9) |
| `dmg_src_name` | `GeoEye-1` (55) |
| `or_src_name` | `ESRI World Imagery` (55) |

## Provenance

From the EMS Rapid Mapping API record of EMSR743 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr743/emsr743-built-up/collection.json).
