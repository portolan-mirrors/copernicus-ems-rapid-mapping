# EMSR922 Wildfire in Montenegro and Bosnia and Herzegovina: natural land use

The natural land use layers (`naturalLandUseA`) of the Copernicus EMS Rapid Mapping activation [EMSR922](https://mapping.emergency.copernicus.eu/activations/EMSR922/), Wildfire in Montenegro and Bosnia and Herzegovina (Wildfire, Bosnia and Herzegovina, Montenegro): 3,416 features from 3 product package(s), AOI 02 Gjerana, 04 Klopot Momce i Krzanja. Rows by `damage_gra`: Affected (3,416). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR922. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR922] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr922-natural-land-use.parquet` (GeoParquet), `emsr922-natural-land-use.pmtiles` (tiles, layer `emsr922-natural-land-use`), `styles/default.json`.

## Columns

32 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `naturalLandUseA` (3,416) |
| `product_type` | `GRA` (3,416) |
| `notation` | `Not Applicable` (3,416) |
| `det_method` | `Automatic extraction` (3,416) |
| `damage_gra` | `Affected` (3,416) |
| `obj_type` | `3-Forests and Semi-natural Areas` (3,269), `2-Agricultural Areas` (146), `4-Wetlands` (1) |
| `info` | `311-Broad-leaved forest` (1,991), `324-Transitional woodland shrub` (785), `333-Sparsely vegetated areas` (369), `321-Natural grassland` (124) |
| `dmg_src_name` | `Legion` (3,416) |
| `or_src_name` | `CLC` (3,416) |

## Provenance

From the EMS Rapid Mapping API record of EMSR922 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR922_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR922_AOI04_GRA_MONIT01_v1.zip`: AOI 04, Grading, monitoring 1, version 1
- `EMSR922_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr922/emsr922-natural-land-use/collection.json).
