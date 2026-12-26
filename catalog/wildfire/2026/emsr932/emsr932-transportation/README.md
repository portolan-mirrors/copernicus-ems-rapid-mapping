# EMSR932 Wildfire in Huelva Province, Spain: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR932](https://mapping.emergency.copernicus.eu/activations/EMSR932/), Wildfire in Huelva Province, Spain (Wildfire, Spain; event 2026-09-15, activated 2026-09-15): 257 features from 1 product package(s), AOI 01 Santa Barbara de Casa. Rows by `damage_gra`: No visible damage (257). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR932. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR932] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr932-transportation.parquet` (GeoParquet), `emsr932-transportation.pmtiles` (tiles, layer `emsr932-transportation`), `styles/default.json`.

## Columns

33 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (257) |
| `product_type` | `GRA` (257) |
| `notation` | `Not Applicable` (257) |
| `det_method` | `Photo-interpretation` (257) |
| `damage_gra` | `No visible damage` (257) |
| `obj_type` | `211-Highways, Streets and Roads` (257) |
| `info` | `21122-Local Road` (110), `21124-Cart Track` (109), `21120-Primary Road` (38) |
| `dmg_src_name` | `Legion` (257) |
| `or_src_name` | `Open Street Map` (257) |

## Provenance

From the EMS Rapid Mapping API record of EMSR932 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr932/emsr932-transportation/collection.json).
