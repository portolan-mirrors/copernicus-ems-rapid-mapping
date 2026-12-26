# EMSR746 Wildfire in Attica region, Greece: natural land use

The natural land use layers (`naturalLandUseA`) of the Copernicus EMS Rapid Mapping activation [EMSR746](https://mapping.emergency.copernicus.eu/activations/EMSR746/), Wildfire in Attica region, Greece (Wildfire, Greece; event 2024-08-11, activated 2024-08-12): 404 features from 1 product package(s), AOI 01 Varnavas. Rows by `damage_gra`: Affected (404). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR746. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR746] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr746-natural-land-use.parquet` (GeoParquet), `emsr746-natural-land-use.pmtiles` (tiles, layer `emsr746-natural-land-use`), `styles/default.json`.

## Columns

30 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `naturalLandUseA` (404) |
| `product_type` | `GRA` (404) |
| `notation` | `Not Applicable` (404) |
| `det_method` | `Automatic extraction` (404) |
| `damage_gra` | `Affected` (404) |
| `obj_type` | `2-Agricultural Areas` (214), `998-Other` (104), `3-Forests and Semi-natural Areas` (84), `4-Wetlands` (2) |
| `info` | `998-Other` (104), `242-Complex cultivation patterns` (82), `243-Land principally occupied by agriculture, with significant areas of natural vegetation` (45), `211-Non-irrigated arable land` (39) |
| `dmg_src_name` | `GeoEye-1` (404) |
| `or_src_name` | `CLC` (404) |

## Provenance

From the EMS Rapid Mapping API record of EMSR746 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr746/emsr746-natural-land-use/collection.json).
