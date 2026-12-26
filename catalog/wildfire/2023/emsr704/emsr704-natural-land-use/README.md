# EMSR704 Wildfire in Valencia region, Spain: natural land use

The natural land use layers (`naturalLandUseA`) of the Copernicus EMS Rapid Mapping activation [EMSR704](https://mapping.emergency.copernicus.eu/activations/EMSR704/), Wildfire in Valencia region, Spain (Wildfire, Spain; event 2023-11-02, activated 2023-11-02): 240 features from 1 product package(s), AOI 01 Villalonga. Rows by `damage_gra`: Affected (240). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR704. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR704] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr704-natural-land-use.parquet` (GeoParquet), `emsr704-natural-land-use.pmtiles` (tiles, layer `emsr704-natural-land-use`), `styles/default.json`.

## Columns

30 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `naturalLandUseA` (240) |
| `product_type` | `GRA` (240) |
| `notation` | `Not Applicable` (240) |
| `det_method` | `Automatic extraction` (240) |
| `damage_gra` | `Affected` (240) |
| `obj_type` | `2-Agricultural Areas` (121), `3-Forests and Semi-natural Areas` (105), `998-Other` (14) |
| `info` | `222-Fruit trees and berry plantations` (119), `321-Natural grassland` (41), `323-Sclerophyllous vegetation` (40), `312-Coniferous forest` (23) |
| `dmg_src_name` | `SkySat` (185), `PlanetScope` (55) |
| `or_src_name` | `CLC` (240) |

## Provenance

From the EMS Rapid Mapping API record of EMSR704 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr704/emsr704-natural-land-use/collection.json).
