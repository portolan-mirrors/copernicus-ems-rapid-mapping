# EMSR738 Wildfire in Bulgaria: natural land use

The natural land use layers (`naturalLandUseA`) of the Copernicus EMS Rapid Mapping activation [EMSR738](https://mapping.emergency.copernicus.eu/activations/EMSR738/), Wildfire in Bulgaria (Wildfire, Bulgaria; event 2024-07-18, activated 2024-07-18): 747 features from 1 product package(s), AOI 01 Gorska Polyana. Rows by `damage_gra`: Affected (747). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR738. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR738] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr738-natural-land-use.parquet` (GeoParquet), `emsr738-natural-land-use.pmtiles` (tiles, layer `emsr738-natural-land-use`), `styles/default.json`.

## Columns

30 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `naturalLandUseA` (747) |
| `product_type` | `GRA` (747) |
| `notation` | `Not Applicable` (747) |
| `det_method` | `Automatic extraction` (747) |
| `damage_gra` | `Affected` (747) |
| `obj_type` | `3-Forests and Semi-natural Areas` (429), `2-Agricultural Areas` (286), `998-Other` (32) |
| `info` | `311-Broad-leaved forest` (210), `243-Land principally occupied by agriculture, with significant areas of natural vegetation` (176), `324-Transitional woodland shrub` (115), `211-Non-irrigated arable land` (98) |
| `dmg_src_name` | `WorldView-3` (747) |
| `or_src_name` | `CLC` (747) |

## Provenance

From the EMS Rapid Mapping API record of EMSR738 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr738/emsr738-natural-land-use/collection.json).
