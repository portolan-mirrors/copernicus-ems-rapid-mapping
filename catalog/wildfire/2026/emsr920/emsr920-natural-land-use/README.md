# EMSR920 Wildfire in Huertgen Forest, Germany and Belgium: natural land use

The natural land use layers (`naturalLandUseA`) of the Copernicus EMS Rapid Mapping activation [EMSR920](https://mapping.emergency.copernicus.eu/activations/EMSR920/), Wildfire in Huertgen Forest, Germany and Belgium (Wildfire, Germany, Belgium): 189 features from 2 product package(s), AOI 01 Huertgen Forest, 03 Hautes - Fagnes. Rows by `damage_gra`: Affected (189). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR920. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR920] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr920-natural-land-use.parquet` (GeoParquet), `emsr920-natural-land-use.pmtiles` (tiles, layer `emsr920-natural-land-use`), `styles/default.json`.

## Columns

32 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `naturalLandUseA` (189) |
| `product_type` | `GRA` (189) |
| `notation` | `Not Applicable` (189) |
| `det_method` | `Automatic extraction` (189) |
| `damage_gra` | `Affected` (189) |
| `obj_type` | `3-Forests and Semi-natural Areas` (182), `4-Wetlands` (5), `2-Agricultural Areas` (2) |
| `info` | `312-Coniferous forest` (93), `311-Broad-leaved forest` (71), `313-Mixed forest` (14), `412-Peatbogs` (5) |
| `dmg_src_name` | `WorldView-3` (147), `GeoSat-2` (42) |
| `or_src_name` | `CLC` (189) |

## Provenance

From the EMS Rapid Mapping API record of EMSR920 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR920_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR920_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr920/emsr920-natural-land-use/collection.json).
