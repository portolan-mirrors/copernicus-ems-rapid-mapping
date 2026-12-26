# EMSR937 Mass Movement in Manteigas, Portugal: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR937](https://mapping.emergency.copernicus.eu/activations/EMSR937/), Mass Movement in Manteigas, Portugal (Mass movement, Portugal; event 2026-11-18, activated 2026-11-20): 347 features from 1 product package(s), AOI 01 Manteigas. Rows by `damage_gra`: No visible damage (336), Possibly damaged (11). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR937. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR937] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr937-transportation.parquet` (GeoParquet), `emsr937-transportation.pmtiles` (tiles, layer `emsr937-transportation`), `styles/default.json`.

## Columns

33 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (347) |
| `product_type` | `GRA` (347) |
| `notation` | `Not Applicable` (347) |
| `det_method` | `Photo-interpretation` (347) |
| `damage_gra` | `No visible damage` (336), `Possibly damaged` (11) |
| `obj_type` | `211-Highways, Streets and Roads` (347) |
| `info` | `21122-Local Road` (231), `21124-Cart Track` (77), `21120-Primary Road` (25), `21121-Secondary Road` (14) |
| `dmg_src_name` | `Pleiades Neo` (347) |
| `or_src_name` | `Open Street Map` (347) |

## Provenance

From the EMS Rapid Mapping API record of EMSR937 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/mass-movement/emsr937/emsr937-transportation/collection.json).
