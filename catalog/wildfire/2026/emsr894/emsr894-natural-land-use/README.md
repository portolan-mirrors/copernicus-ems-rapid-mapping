# EMSR894 Wildfire in Fontainebleau, France: natural land use

The natural land use layers (`naturalLandUseA`) of the Copernicus EMS Rapid Mapping activation [EMSR894](https://mapping.emergency.copernicus.eu/activations/EMSR894/), Wildfire in Fontainebleau, France (Wildfire, France): 343 features from 2 product package(s), AOI 01 Fontainebleau. Rows by `damage_gra`: Affected (343). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR894. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR894] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr894-natural-land-use.parquet` (GeoParquet), `emsr894-natural-land-use.pmtiles` (tiles, layer `emsr894-natural-land-use`), `styles/default.json`.

## Columns

32 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `naturalLandUseA` (343) |
| `product_type` | `GRA` (343) |
| `notation` | `Not Applicable` (343) |
| `det_method` | `Automatic extraction` (343) |
| `damage_gra` | `Affected` (343) |
| `obj_type` | `3-Forests and Semi-natural Areas` (337), `998-Other` (6) |
| `info` | `312-Coniferous forest` (182), `311-Broad-leaved forest` (111), `313-Mixed forest` (36), `324-Transitional woodland shrub` (8) |
| `dmg_src_name` | `Legion` (343) |
| `or_src_name` | `CLC` (343) |

## Provenance

From the EMS Rapid Mapping API record of EMSR894 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR894_AOI01_GRA_MONIT01_v1.zip`: AOI 01, Grading, monitoring 1, version 1
- `EMSR894_AOI01_GRA_PRODUCT_v2.zip`: AOI 01, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr894/emsr894-natural-land-use/collection.json).
