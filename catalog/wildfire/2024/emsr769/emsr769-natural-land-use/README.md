# EMSR769 Wildfire in Geraki, Greece: natural land use

The natural land use layers (`naturalLandUseA`) of the Copernicus EMS Rapid Mapping activation [EMSR769](https://mapping.emergency.copernicus.eu/activations/EMSR769/), Wildfire in Geraki, Greece (Wildfire, Greece): 221 features from 2 product package(s), AOI 01 Geraki. Rows by `damage_gra`: Affected (221). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR769. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR769] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr769-natural-land-use.parquet` (GeoParquet), `emsr769-natural-land-use.pmtiles` (tiles, layer `emsr769-natural-land-use`), `styles/default.json`.

## Columns

30 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `naturalLandUseA` (221) |
| `product_type` | `GRA` (221) |
| `notation` | `Not Applicable` (221) |
| `det_method` | `Automatic extraction` (221) |
| `damage_gra` | `Affected` (221) |
| `obj_type` | `2-Agricultural Areas` (190), `3-Forests and Semi-natural Areas` (31) |
| `info` | `242-Complex cultivation patterns` (75), `243-Land principally occupied by agriculture, with significant areas of natural vegetation` (57), `221-Vineyards` (52), `313-Mixed forest` (24) |
| `dmg_src_name` | `Pleiades-1A-1B` (221) |
| `or_src_name` | `CLC` (221) |

## Provenance

From the EMS Rapid Mapping API record of EMSR769 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR769_AOI01_GRA_MONIT01_v1.zip`: AOI 01, Grading, monitoring 1, version 1
- `EMSR769_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr769/emsr769-natural-land-use/collection.json).
