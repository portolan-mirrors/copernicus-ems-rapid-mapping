# EMSR885 Wildfire in Aragon, Spain: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR885](https://mapping.emergency.copernicus.eu/activations/EMSR885/), Wildfire in Aragon, Spain (Wildfire, Spain; event 2026-06-25, activated 2026-06-25): 757 features from 1 product package(s), AOI 01 San Esteban de Litera. Rows by `damage_gra`: No visible damage (699), Possibly damaged (40), Damaged (11), and 1 more value (7 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR885. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR885] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr885-transportation.parquet` (GeoParquet), `emsr885-transportation.pmtiles` (tiles, layer `emsr885-transportation`), `styles/default.json`.

## Columns

33 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (757) |
| `product_type` | `GRA` (757) |
| `notation` | `Not Applicable` (757) |
| `det_method` | `Photo-interpretation` (757) |
| `damage_gra` | `No visible damage` (699), `Possibly damaged` (40), `Damaged` (11), `Destroyed` (7) |
| `obj_type` | `211-Highways, Streets and Roads` (757) |
| `info` | `21124-Cart Track` (488), `21122-Local Road` (255), `21121-Secondary Road` (13), `21120-Primary Road` (1) |
| `dmg_src_name` | `Legion` (757) |
| `or_src_name` | `Open Street Map` (757) |

## Provenance

From the EMS Rapid Mapping API record of EMSR885 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr885/emsr885-transportation/collection.json).
