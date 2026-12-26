# EMSR717 Wildfires in Mexico: natural land use

The natural land use layers (`naturalLandUseA`) of the Copernicus EMS Rapid Mapping activation [EMSR717](https://mapping.emergency.copernicus.eu/activations/EMSR717/), Wildfires in Mexico (Wildfire, Mexico): 4,805 features from 2 product package(s), AOI 01 Benito Juarez, 02 La Ciruela. Rows by `damage_gra`: Affected (4,805). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR717. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR717] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr717-natural-land-use.parquet` (GeoParquet), `emsr717-natural-land-use.pmtiles` (tiles, layer `emsr717-natural-land-use`), `styles/default.json`.

## Columns

30 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `naturalLandUseA` (4,805) |
| `product_type` | `GRA` (4,805) |
| `notation` | `Not Applicable` (4,805) |
| `det_method` | `Automatic extraction` (4,805) |
| `damage_gra` | `Affected` (4,805) |
| `obj_type` | `3-Forests and Semi-natural Areas` (4,519), `2-Agricultural Areas` (285), `998-Other` (1) |
| `info` | `31-Forests` (2,089), `311-Broad-leaved forest` (2,036), `24-Heterogeneous agricultural areas` (285), `32-Shrub and/or herbaceous vegetation association` (272) |
| `dmg_src_name` | `WorldView-2` (4,805) |
| `or_src_name` | `Copernicus Global Land Cover` (4,805) |

## Provenance

From the EMS Rapid Mapping API record of EMSR717 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR717_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR717_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr717/emsr717-natural-land-use/collection.json).
