# EMSR671 Wildfire in La Palma, Spain: natural land use

The natural land use layers (`naturalLandUseA`) of the Copernicus EMS Rapid Mapping activation [EMSR671](https://mapping.emergency.copernicus.eu/activations/EMSR671/), Wildfire in La Palma, Spain (Wildfire, Spain; event 2023-07-15, activated 2023-07-15): 86 features from 1 product package(s), AOI 01 Puntagorda. Rows by `damage_gra`: Affected (86). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR671. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR671] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr671-natural-land-use.parquet` (GeoParquet), `emsr671-natural-land-use.pmtiles` (tiles, layer `emsr671-natural-land-use`), `styles/default.json`.

## Columns

30 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `naturalLandUseA` (86) |
| `product_type` | `GRA` (86) |
| `notation` | `Not Applicable` (86) |
| `det_method` | `Automatic extraction` (86) |
| `damage_gra` | `Affected` (86) |
| `obj_type` | `3-Forests and Semi-natural Areas` (58), `2-Agricultural Areas` (28) |
| `info` | `332-Bare rock` (20), `312-Coniferous forest` (16), `323-Sclerophyllous vegetation` (13), `221-Vineyards` (13) |
| `dmg_src_name` | `Pleiades-1A-1B` (86) |
| `or_src_name` | `CLC` (86) |

## Provenance

From the EMS Rapid Mapping API record of EMSR671 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr671/emsr671-natural-land-use/collection.json).
