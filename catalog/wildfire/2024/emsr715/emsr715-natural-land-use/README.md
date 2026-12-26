# EMSR715 Wildfire in Valparaiso region, Chile: natural land use

The natural land use layers (`naturalLandUseA`) of the Copernicus EMS Rapid Mapping activation [EMSR715](https://mapping.emergency.copernicus.eu/activations/EMSR715/), Wildfire in Valparaiso region, Chile (Wildfire, Chile): 7,865 features from 3 product package(s), AOI 01 Valparaiso, 02 Santa Cruz, 03 Malalcahuello. Rows by `damage_gra`: Affected (7,865). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR715. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR715] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr715-natural-land-use.parquet` (GeoParquet), `emsr715-natural-land-use.pmtiles` (tiles, layer `emsr715-natural-land-use`), `styles/default.json`.

## Columns

30 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `naturalLandUseA` (7,865) |
| `product_type` | `GRA` (7,865) |
| `notation` | `Not Applicable` (7,865) |
| `det_method` | `Automatic extraction` (7,865) |
| `damage_gra` | `Affected` (7,865) |
| `obj_type` | `3-Forests and Semi-natural Areas` (6,978), `2-Agricultural Areas` (562), `998-Other` (298), `4-Wetlands` (27) |
| `info` | `32-Shrub and/or herbaceous vegetation association` (3,145), `31-Forests` (2,937), `311-Broad-leaved forest` (887), `24-Heterogeneous agricultural areas` (562) |
| `dmg_src_name` | `WorldView-2` (5,400), `Sentinel-2` (2,465) |
| `or_src_name` | `Copernicus Global Land Cover` (7,865) |

## Provenance

From the EMS Rapid Mapping API record of EMSR715 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR715_AOI01_GRA_PRODUCT_v3.zip`: AOI 01, Grading, first product, version 3
- `EMSR715_AOI02_GRA_PRODUCT_v2.zip`: AOI 02, Grading, first product, version 2
- `EMSR715_AOI03_GRA_PRODUCT_v2.zip`: AOI 03, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr715/emsr715-natural-land-use/collection.json).
