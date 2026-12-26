# EMSR924 Wildfire in Friuli, Italy: natural land use

The natural land use layers (`naturalLandUseA`) of the Copernicus EMS Rapid Mapping activation [EMSR924](https://mapping.emergency.copernicus.eu/activations/EMSR924/), Wildfire in Friuli, Italy (Wildfire, Italy; event 2026-08-13, activated 2026-08-16): 513 features from 1 product package(s), AOI 01 Tolmezzo. Rows by `damage_gra`: Affected (513). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR924. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR924] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr924-natural-land-use.parquet` (GeoParquet), `emsr924-natural-land-use.pmtiles` (tiles, layer `emsr924-natural-land-use`), `styles/default.json`.

## Columns

32 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `naturalLandUseA` (513) |
| `product_type` | `GRA` (513) |
| `notation` | `Not Applicable` (513) |
| `det_method` | `Automatic extraction` (513) |
| `damage_gra` | `Affected` (513) |
| `obj_type` | `3-Forests and Semi-natural Areas` (477), `2-Agricultural Areas` (36) |
| `info` | `313-Mixed forest` (209), `311-Broad-leaved forest` (102), `324-Transitional woodland shrub` (83), `333-Sparsely vegetated areas` (40) |
| `dmg_src_name` | `Legion` (513) |
| `or_src_name` | `CLC` (513) |

## Provenance

From the EMS Rapid Mapping API record of EMSR924 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr924/emsr924-natural-land-use/collection.json).
