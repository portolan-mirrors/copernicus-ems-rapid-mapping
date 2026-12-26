# EMSR727 Wildfires in Guatemala: natural land use

The natural land use layers (`naturalLandUseA`) of the Copernicus EMS Rapid Mapping activation [EMSR727](https://mapping.emergency.copernicus.eu/activations/EMSR727/), Wildfires in Guatemala (Wildfire, Guatemala): 8,777 features from 2 product package(s), AOI 04 El Peru, 08 Jacaltenango. Rows by `damage_gra`: Affected (8,777). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR727. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR727] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr727-natural-land-use.parquet` (GeoParquet), `emsr727-natural-land-use.pmtiles` (tiles, layer `emsr727-natural-land-use`), `styles/default.json`.

## Columns

30 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `naturalLandUseA` (8,777) |
| `product_type` | `GRA` (8,777) |
| `notation` | `Not Applicable` (8,777) |
| `det_method` | `Automatic extraction` (8,777) |
| `damage_gra` | `Affected` (8,777) |
| `obj_type` | `3-Forests and Semi-natural Areas` (6,615), `2-Agricultural Areas` (1,774), `4-Wetlands` (342), `998-Other` (46) |
| `info` | `311-Broad-leaved forest` (3,092), `31-Forests` (2,986), `24-Heterogeneous agricultural areas` (1,774), `32-Shrub and/or herbaceous vegetation association` (527) |
| `dmg_src_name` | `WorldView-3` (8,396), `Sentinel-2` (381) |
| `or_src_name` | `Copernicus Global Land Cover` (8,777) |

## Provenance

From the EMS Rapid Mapping API record of EMSR727 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR727_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR727_AOI08_GRA_PRODUCT_v1.zip`: AOI 08, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr727/emsr727-natural-land-use/collection.json).
