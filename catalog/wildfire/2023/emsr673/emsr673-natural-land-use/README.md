# EMSR673 Wildfire in western Attica, Greece: natural land use

The natural land use layers (`naturalLandUseA`) of the Copernicus EMS Rapid Mapping activation [EMSR673](https://mapping.emergency.copernicus.eu/activations/EMSR673/), Wildfire in western Attica, Greece (Wildfire, Greece; event 2023-07-17, activated 2023-07-18): 166 features from 1 product package(s), AOI 01 Panakto. Rows by `damage_gra`: Affected (166). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR673. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR673] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr673-natural-land-use.parquet` (GeoParquet), `emsr673-natural-land-use.pmtiles` (tiles, layer `emsr673-natural-land-use`), `styles/default.json`.

## Columns

30 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `naturalLandUseA` (166) |
| `product_type` | `GRA` (166) |
| `notation` | `Not Applicable` (166) |
| `det_method` | `Automatic extraction` (166) |
| `damage_gra` | `Affected` (166) |
| `obj_type` | `3-Forests and Semi-natural Areas` (88), `2-Agricultural Areas` (55), `998-Other` (23) |
| `info` | `323-Sclerophyllous vegetation` (38), `242-Complex cultivation patterns` (24), `998-Other` (23), `324-Transitional woodland shrub` (20) |
| `dmg_src_name` | `WorldView-2` (166) |
| `or_src_name` | `CLC` (166) |

## Provenance

From the EMS Rapid Mapping API record of EMSR673 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr673/emsr673-natural-land-use/collection.json).
