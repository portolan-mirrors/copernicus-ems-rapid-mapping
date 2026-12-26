# EMSR733 Wildfire in Attica, Greece: natural land use

The natural land use layers (`naturalLandUseA`) of the Copernicus EMS Rapid Mapping activation [EMSR733](https://mapping.emergency.copernicus.eu/activations/EMSR733/), Wildfire in Attica, Greece (Wildfire, Greece): 97 features from 3 product package(s), AOI 01 Katsimidhi, 02 Stamata, 03 Keratea. Rows by `damage_gra`: Affected (97). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR733. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR733] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr733-natural-land-use.parquet` (GeoParquet), `emsr733-natural-land-use.pmtiles` (tiles, layer `emsr733-natural-land-use`), `styles/default.json`.

## Columns

30 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `naturalLandUseA` (97) |
| `product_type` | `GRA` (97) |
| `notation` | `Not Applicable` (97) |
| `det_method` | `Automatic extraction` (97) |
| `damage_gra` | `Affected` (97) |
| `obj_type` | `2-Agricultural Areas` (50), `3-Forests and Semi-natural Areas` (37), `998-Other` (10) |
| `info` | `243-Land principally occupied by agriculture, with significant areas of natural vegetation` (30), `242-Complex cultivation patterns` (20), `312-Coniferous forest` (12), `324-Transitional woodland shrub` (10) |
| `dmg_src_name` | `WorldView-3` (97) |
| `or_src_name` | `CLC` (97) |

## Provenance

From the EMS Rapid Mapping API record of EMSR733 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR733_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR733_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR733_AOI03_GRA_PRODUCT_v2.zip`: AOI 03, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr733/emsr733-natural-land-use/collection.json).
