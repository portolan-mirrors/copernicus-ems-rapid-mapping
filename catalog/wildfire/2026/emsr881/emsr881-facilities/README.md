# EMSR881 Forest fire in Huelva, Spain: facilities

The facilities layers (`facilitiesA`) of the Copernicus EMS Rapid Mapping activation [EMSR881](https://mapping.emergency.copernicus.eu/activations/EMSR881/), Forest fire in Huelva, Spain (Wildfire, Spain; event 2026-06-08, activated 2026-06-10): 2 features from 1 product package(s), AOI 01 Gibraleon. Rows by `damage_gra`: Possibly damaged (2). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR881. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR881] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr881-facilities.parquet` (GeoParquet), `emsr881-facilities.pmtiles` (tiles, layer `emsr881-facilities`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `facilitiesA` (2) |
| `product_type` | `GRA` (2) |
| `notation` | `Not Applicable` (2) |
| `det_method` | `Photo-interpretation` (2) |
| `damage_gra` | `Possibly damaged` (2) |
| `obj_type` | `23-Complex Constructions on Industrial Sites` (2) |
| `info` | `2301-Constructions for mining or extraction` (2) |
| `dmg_src_name` | `Legion` (2) |
| `or_src_name` | `Open Street Map` (2) |

## Provenance

From the EMS Rapid Mapping API record of EMSR881 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr881/emsr881-facilities/collection.json).
