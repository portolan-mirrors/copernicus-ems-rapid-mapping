# EMSR676 Wildfire in Aigio, Peloponnese, Greece: natural land use

The natural land use layers (`naturalLandUseA`) of the Copernicus EMS Rapid Mapping activation [EMSR676](https://mapping.emergency.copernicus.eu/activations/EMSR676/), Wildfire in Aigio, Peloponnese, Greece (Wildfire, Greece): 144 features from 2 product package(s), AOI 01 Aigio. Rows by `damage_gra`: Affected (144). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR676. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR676] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr676-natural-land-use.parquet` (GeoParquet), `emsr676-natural-land-use.pmtiles` (tiles, layer `emsr676-natural-land-use`), `styles/default.json`.

## Columns

30 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `naturalLandUseA` (144) |
| `product_type` | `GRA` (144) |
| `notation` | `Not Applicable` (144) |
| `det_method` | `Automatic extraction` (144) |
| `damage_gra` | `Affected` (144) |
| `obj_type` | `2-Agricultural Areas` (101), `3-Forests and Semi-natural Areas` (35), `998-Other` (8) |
| `info` | `223-Olive groves` (27), `324-Transitional woodland shrub` (23), `222-Fruit trees and berry plantations` (20), `242-Complex cultivation patterns` (20) |
| `dmg_src_name` | `Pleiades-1A-1B` (88), `SPOT-6-7` (56) |
| `or_src_name` | `CLC` (144) |

## Provenance

From the EMS Rapid Mapping API record of EMSR676 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR676_AOI01_GRA_MONIT01_v1.zip`: AOI 01, Grading, monitoring 1, version 1
- `EMSR676_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr676/emsr676-natural-land-use/collection.json).
