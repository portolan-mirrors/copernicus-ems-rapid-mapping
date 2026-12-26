# EMSR678 Wildfire in Euboea Prefecture, Greece: natural land use

The natural land use layers (`naturalLandUseA`) of the Copernicus EMS Rapid Mapping activation [EMSR678](https://mapping.emergency.copernicus.eu/activations/EMSR678/), Wildfire in Euboea Prefecture, Greece (Wildfire, Greece): 116 features from 2 product package(s), AOI 01 Karistos. Rows by `damage_gra`: Affected (116). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR678. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR678] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr678-natural-land-use.parquet` (GeoParquet), `emsr678-natural-land-use.pmtiles` (tiles, layer `emsr678-natural-land-use`), `styles/default.json`.

## Columns

30 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `naturalLandUseA` (116) |
| `product_type` | `GRA` (116) |
| `notation` | `Not Applicable` (116) |
| `det_method` | `Automatic extraction` (116) |
| `damage_gra` | `Affected` (116) |
| `obj_type` | `3-Forests and Semi-natural Areas` (77), `2-Agricultural Areas` (23), `998-Other` (16) |
| `info` | `321-Natural grassland` (26), `323-Sclerophyllous vegetation` (22), `333-Sparsely vegetated areas` (18), `243-Land principally occupied by agriculture, with significant areas of natural vegetation` (17) |
| `dmg_src_name` | `Pleiades-1A-1B` (116) |
| `or_src_name` | `CLC` (116) |

## Provenance

From the EMS Rapid Mapping API record of EMSR678 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR678_AOI01_GRA_MONIT01_v1.zip`: AOI 01, Grading, monitoring 1, version 1
- `EMSR678_AOI01_GRA_PRODUCT_v2.zip`: AOI 01, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr678/emsr678-natural-land-use/collection.json).
