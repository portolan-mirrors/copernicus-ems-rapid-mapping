# EMSR677 Wildfire in Corfu, Greece: natural land use

The natural land use layers (`naturalLandUseA`) of the Copernicus EMS Rapid Mapping activation [EMSR677](https://mapping.emergency.copernicus.eu/activations/EMSR677/), Wildfire in Corfu, Greece (Wildfire, Greece; event 2023-07-23, activated 2023-07-24): 137 features from 1 product package(s), AOI 01 Kerkira. Rows by `damage_gra`: Affected (137). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR677. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR677] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr677-natural-land-use.parquet` (GeoParquet), `emsr677-natural-land-use.pmtiles` (tiles, layer `emsr677-natural-land-use`), `styles/default.json`.

## Columns

30 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `naturalLandUseA` (137) |
| `product_type` | `GRA` (137) |
| `notation` | `Not Applicable` (137) |
| `det_method` | `Automatic extraction` (137) |
| `damage_gra` | `Affected` (137) |
| `obj_type` | `3-Forests and Semi-natural Areas` (88), `2-Agricultural Areas` (44), `998-Other` (5) |
| `info` | `323-Sclerophyllous vegetation` (61), `243-Land principally occupied by agriculture, with significant areas of natural vegetation` (31), `321-Natural grassland` (13), `242-Complex cultivation patterns` (11) |
| `dmg_src_name` | `Pleiades-1A-1B` (137) |
| `or_src_name` | `CLC` (137) |

## Provenance

From the EMS Rapid Mapping API record of EMSR677 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr677/emsr677-natural-land-use/collection.json).
