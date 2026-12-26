# EMSR735 Wildfire in Kos, Greece: natural land use

The natural land use layers (`naturalLandUseA`) of the Copernicus EMS Rapid Mapping activation [EMSR735](https://mapping.emergency.copernicus.eu/activations/EMSR735/), Wildfire in Kos, Greece (Wildfire, Greece; event 2024-07-01, activated 2024-07-02): 230 features from 1 product package(s), AOI 01 Kos. Rows by `damage_gra`: Affected (230). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR735. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR735] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr735-natural-land-use.parquet` (GeoParquet), `emsr735-natural-land-use.pmtiles` (tiles, layer `emsr735-natural-land-use`), `styles/default.json`.

## Columns

30 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `naturalLandUseA` (230) |
| `product_type` | `GRA` (230) |
| `notation` | `Not Applicable` (230) |
| `det_method` | `Automatic extraction` (230) |
| `damage_gra` | `Affected` (230) |
| `obj_type` | `2-Agricultural Areas` (161), `3-Forests and Semi-natural Areas` (69) |
| `info` | `223-Olive groves` (85), `211-Non-irrigated arable land` (76), `323-Sclerophyllous vegetation` (35), `321-Natural grassland` (34) |
| `dmg_src_name` | `GeoEye-1` (230) |
| `or_src_name` | `CLC` (230) |

## Provenance

From the EMS Rapid Mapping API record of EMSR735 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr735/emsr735-natural-land-use/collection.json).
