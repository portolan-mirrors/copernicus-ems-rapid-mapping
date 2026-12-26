# EMSR807 Wildfire in Greece: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR807](https://mapping.emergency.copernicus.eu/activations/EMSR807/), Wildfire in Greece (Wildfire, Greece): 1,561 features from 2 product package(s), AOI 01 Thymari. Rows by `damage_gra`: No visible damage (1,561). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR807. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR807] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr807-transportation.parquet` (GeoParquet), `emsr807-transportation.pmtiles` (tiles, layer `emsr807-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (1,561) |
| `product_type` | `GRA` (1,561) |
| `notation` | `Not Applicable` (1,561) |
| `det_method` | `Photo-interpretation` (1,561) |
| `damage_gra` | `No visible damage` (1,561) |
| `obj_type` | `211-Highways, Streets and Roads` (1,531), `212-Railways` (30) |
| `info` | `21122-Local Road` (911), `21124-Cart Track` (318), `21120-Primary Road` (289), `2121-Long-distance railways` (30) |
| `dmg_src_name` | `SPOT-6-7` (1,185), `GeoEye-1` (376) |
| `or_src_name` | `Open Street Map` (1,548), `WorldView-3` (13) |

## Provenance

From the EMS Rapid Mapping API record of EMSR807 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR807_AOI01_GRA_MONIT01_v2.zip`: AOI 01, Grading, monitoring 1, version 2
- `EMSR807_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr807/emsr807-transportation/collection.json).
