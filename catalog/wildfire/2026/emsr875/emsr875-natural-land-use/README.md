# EMSR875 Wildfire in Bavaria, Germany: natural land use

The natural land use layers (`naturalLandUseA`) of the Copernicus EMS Rapid Mapping activation [EMSR875](https://mapping.emergency.copernicus.eu/activations/EMSR875/), Wildfire in Bavaria, Germany (Wildfire, Germany; event 2026-05-03, activated 2026-05-05): 21 features from 1 product package(s), AOI 01 Sauruesselkopf. Rows by `damage_gra`: Affected (21). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR875. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR875] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr875-natural-land-use.parquet` (GeoParquet), `emsr875-natural-land-use.pmtiles` (tiles, layer `emsr875-natural-land-use`), `styles/default.json`.

## Columns

30 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `naturalLandUseA` (21) |
| `product_type` | `GRA` (21) |
| `notation` | `Not Applicable` (21) |
| `det_method` | `Automatic extraction` (21) |
| `damage_gra` | `Affected` (21) |
| `obj_type` | `3-Forests and Semi-natural Areas` (21) |
| `info` | `313-Mixed forest` (21) |
| `dmg_src_name` | `Legion` (21) |
| `or_src_name` | `CLC` (21) |

## Provenance

From the EMS Rapid Mapping API record of EMSR875 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr875/emsr875-natural-land-use/collection.json).
