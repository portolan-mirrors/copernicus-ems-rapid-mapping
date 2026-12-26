# EMSR898 Wildfire in La Mierla, Spain: natural land use

The natural land use layers (`naturalLandUseA`) of the Copernicus EMS Rapid Mapping activation [EMSR898](https://mapping.emergency.copernicus.eu/activations/EMSR898/), Wildfire in La Mierla, Spain (Wildfire, Spain): 30,581 features from 2 product package(s), AOI 01 La Mierla, 02 Selas. Rows by `damage_gra`: Affected (30,581). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR898. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR898] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr898-natural-land-use.parquet` (GeoParquet), `emsr898-natural-land-use.pmtiles` (tiles, layer `emsr898-natural-land-use`), `styles/default.json`.

## Columns

32 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `naturalLandUseA` (30,581) |
| `product_type` | `GRA` (30,581) |
| `notation` | `Not Applicable` (30,581) |
| `det_method` | `Automatic extraction` (30,581) |
| `damage_gra` | `Affected` (30,581) |
| `obj_type` | `3-Forests and Semi-natural Areas` (27,366), `2-Agricultural Areas` (2,806), `998-Other` (409) |
| `info` | `312-Coniferous forest` (12,120), `323-Sclerophyllous vegetation` (4,507), `321-Natural grassland` (4,342), `313-Mixed forest` (2,296) |
| `dmg_src_name` | `Legion` (30,581) |
| `or_src_name` | `CLC` (30,581) |

## Provenance

From the EMS Rapid Mapping API record of EMSR898 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR898_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR898_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr898/emsr898-natural-land-use/collection.json).
