# EMSR906 Wildfires in Province of Leon, Spain: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR906](https://mapping.emergency.copernicus.eu/activations/EMSR906/), Wildfires in Province of Leon, Spain (Wildfire, Spain): 760 features from 2 product package(s), AOI 01 Castropodame, 02 Murias-de-Ponjos. Rows by `damage_gra`: No visible damage (760). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR906. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR906] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr906-transportation.parquet` (GeoParquet), `emsr906-transportation.pmtiles` (tiles, layer `emsr906-transportation`), `styles/default.json`.

## Columns

33 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (760) |
| `product_type` | `GRA` (760) |
| `notation` | `Not Applicable` (760) |
| `det_method` | `Photo-interpretation` (760) |
| `damage_gra` | `No visible damage` (760) |
| `obj_type` | `211-Highways, Streets and Roads` (759), `212-Railways` (1) |
| `info` | `21124-Cart Track` (378), `21122-Local Road` (337), `21121-Secondary Road` (44), `2121-Long-distance railways` (1) |
| `dmg_src_name` | `SPOT-6-7` (388), `Legion` (372) |
| `or_src_name` | `Open Street Map` (760) |

## Provenance

From the EMS Rapid Mapping API record of EMSR906 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR906_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR906_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr906/emsr906-transportation/collection.json).
