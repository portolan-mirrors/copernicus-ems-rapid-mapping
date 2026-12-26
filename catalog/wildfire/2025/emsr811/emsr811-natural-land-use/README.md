# EMSR811 Wildfire in Latakia, Syria: natural land use

The natural land use layers (`naturalLandUseA`) of the Copernicus EMS Rapid Mapping activation [EMSR811](https://mapping.emergency.copernicus.eu/activations/EMSR811/), Wildfire in Latakia, Syria (Wildfire, Syria; event 2025-07-03, activated 2025-07-07): 7,462 features from 1 product package(s), AOI 01 Turkmen Mountain. Rows by `damage_gra`: Affected (7,462). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR811. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR811] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr811-natural-land-use.parquet` (GeoParquet), `emsr811-natural-land-use.pmtiles` (tiles, layer `emsr811-natural-land-use`), `styles/default.json`.

## Columns

30 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `naturalLandUseA` (7,462) |
| `product_type` | `GRA` (7,462) |
| `notation` | `Not Applicable` (7,462) |
| `det_method` | `Automatic extraction` (7,462) |
| `damage_gra` | `Affected` (7,462) |
| `obj_type` | `3-Forests and Semi-natural Areas` (7,083), `2-Agricultural Areas` (305), `998-Other` (74) |
| `info` | `312-Coniferous forest` (3,130), `31-Forests` (2,710), `32-Shrub and/or herbaceous vegetation association` (1,199), `24-Heterogeneous agricultural areas` (305) |
| `dmg_src_name` | `GeoEye-1` (7,462) |
| `or_src_name` | `Copernicus Global Land Cover` (7,462) |

## Provenance

From the EMS Rapid Mapping API record of EMSR811 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr811/emsr811-natural-land-use/collection.json).
