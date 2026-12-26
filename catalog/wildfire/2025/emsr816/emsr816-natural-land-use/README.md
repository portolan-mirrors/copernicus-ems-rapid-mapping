# EMSR816 Wildfire in Albania: natural land use

The natural land use layers (`naturalLandUseA`) of the Copernicus EMS Rapid Mapping activation [EMSR816](https://mapping.emergency.copernicus.eu/activations/EMSR816/), Wildfire in Albania (Wildfire, Albania): 1,365 features from 2 product package(s), AOI 01 Gure Lure, 02 Dukat. Rows by `damage_gra`: Affected (1,365). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR816. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR816] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr816-natural-land-use.parquet` (GeoParquet), `emsr816-natural-land-use.pmtiles` (tiles, layer `emsr816-natural-land-use`), `styles/default.json`.

## Columns

30 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `naturalLandUseA` (1,365) |
| `product_type` | `GRA` (1,365) |
| `notation` | `Not Applicable` (1,365) |
| `det_method` | `Automatic extraction` (1,365) |
| `damage_gra` | `Affected` (1,365) |
| `obj_type` | `3-Forests and Semi-natural Areas` (1,336), `2-Agricultural Areas` (27), `998-Other` (2) |
| `info` | `312-Coniferous forest` (333), `321-Natural grassland` (255), `311-Broad-leaved forest` (248), `324-Transitional woodland shrub` (170) |
| `dmg_src_name` | `Pleiades-1A-1B` (695), `SPOT-6-7` (670) |
| `or_src_name` | `CLC` (1,365) |

## Provenance

From the EMS Rapid Mapping API record of EMSR816 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR816_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR816_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr816/emsr816-natural-land-use/collection.json).
