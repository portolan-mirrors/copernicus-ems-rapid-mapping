# EMSR909 Wildfires in Viotia, Greece: natural land use

The natural land use layers (`naturalLandUseA`) of the Copernicus EMS Rapid Mapping activation [EMSR909](https://mapping.emergency.copernicus.eu/activations/EMSR909/), Wildfires in Viotia, Greece (Wildfire, Greece; event 2026-07-31, activated 2026-07-31): 2,962 features from 1 product package(s), AOI 01 Vilia. Rows by `damage_gra`: Affected (2,962). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR909. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR909] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr909-natural-land-use.parquet` (GeoParquet), `emsr909-natural-land-use.pmtiles` (tiles, layer `emsr909-natural-land-use`), `styles/default.json`.

## Columns

32 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `naturalLandUseA` (2,962) |
| `product_type` | `GRA` (2,962) |
| `notation` | `Not Applicable` (2,962) |
| `det_method` | `Automatic extraction` (2,962) |
| `damage_gra` | `Affected` (2,962) |
| `obj_type` | `3-Forests and Semi-natural Areas` (1,680), `2-Agricultural Areas` (1,091), `998-Other` (191) |
| `info` | `323-Sclerophyllous vegetation` (652), `223-Olive groves` (508), `324-Transitional woodland shrub` (415), `312-Coniferous forest` (389) |
| `dmg_src_name` | `SPOT-6-7` (2,962) |
| `or_src_name` | `CLC` (2,962) |

## Provenance

From the EMS Rapid Mapping API record of EMSR909 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr909/emsr909-natural-land-use/collection.json).
