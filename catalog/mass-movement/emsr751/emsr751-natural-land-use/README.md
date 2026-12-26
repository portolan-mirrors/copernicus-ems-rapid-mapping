# EMSR751 Mass movement in Campania Region, Italy: natural land use

The natural land use layers (`naturalLandUseA`) of the Copernicus EMS Rapid Mapping activation [EMSR751](https://mapping.emergency.copernicus.eu/activations/EMSR751/), Mass movement in Campania Region, Italy (Mass movement, Italy; event 2024-08-27, activated 2024-09-01): 10 features from 1 product package(s), AOI 01 San Felice a Cancello. Rows by `source_layer`: naturalLandUseA (10). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR751. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR751] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr751-natural-land-use.parquet` (GeoParquet), `emsr751-natural-land-use.pmtiles` (tiles, layer `emsr751-natural-land-use`), `styles/default.json`.

## Columns

29 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `naturalLandUseA` (10) |
| `product_type` | `REF` (10) |
| `notation` | `Not Applicable` (10) |
| `det_method` | `Not Applicable` (10) |
| `obj_type` | `2-Agricultural Areas` (5), `3-Forests and Semi-natural Areas` (4), `998-Other` (1) |
| `info` | `311-Broad-leaved forest` (2), `222-Fruit trees and berry plantations` (2), `242-Complex cultivation patterns` (1), `998-Other` (1) |
| `dmg_src_name` | `Not Applicable` (10) |
| `or_src_name` | `CLC` (10) |

## Provenance

From the EMS Rapid Mapping API record of EMSR751 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/mass-movement/emsr751/emsr751-natural-land-use/collection.json).
