# EMSR917 Wildfire in Lura National Park, Albania: natural land use

The natural land use layers (`naturalLandUseA`) of the Copernicus EMS Rapid Mapping activation [EMSR917](https://mapping.emergency.copernicus.eu/activations/EMSR917/), Wildfire in Lura National Park, Albania (Wildfire, Albania; event 2026-08-11, activated 2026-08-12): 282 features from 1 product package(s), AOI 02 Kruje. Rows by `damage_gra`: Affected (282). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR917. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR917] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr917-natural-land-use.parquet` (GeoParquet), `emsr917-natural-land-use.pmtiles` (tiles, layer `emsr917-natural-land-use`), `styles/default.json`.

## Columns

32 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `naturalLandUseA` (282) |
| `product_type` | `GRA` (282) |
| `notation` | `Not Applicable` (282) |
| `det_method` | `Automatic extraction` (282) |
| `damage_gra` | `Affected` (282) |
| `obj_type` | `3-Forests and Semi-natural Areas` (204), `998-Other` (43), `2-Agricultural Areas` (35) |
| `info` | `321-Natural grassland` (83), `323-Sclerophyllous vegetation` (52), `998-Other` (43), `334-Burnt areas` (36) |
| `dmg_src_name` | `Legion` (282) |
| `or_src_name` | `CLC` (282) |

## Provenance

From the EMS Rapid Mapping API record of EMSR917 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr917/emsr917-natural-land-use/collection.json).
