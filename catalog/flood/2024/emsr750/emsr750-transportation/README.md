# EMSR750 Flood in Sudan: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR750](https://mapping.emergency.copernicus.eu/activations/EMSR750/), Flood in Sudan (Flood, Sudan): 109 features from 5 product package(s), AOI 01 Arbaat Dam, 02 Khor Maluqirm, 03 Eshnik District, 05 Port Sudan. Rows by `damage_gra`: Destroyed (71), Damaged (25), Possibly damaged (13). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR750. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR750] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr750-transportation.parquet` (GeoParquet), `emsr750-transportation.pmtiles` (tiles, layer `emsr750-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (109) |
| `product_type` | `GRA` (109) |
| `notation` | `Not Applicable` (109) |
| `det_method` | `Photo-interpretation` (109) |
| `damage_gra` | `Destroyed` (71), `Damaged` (25), `Possibly damaged` (13) |
| `obj_type` | `211-Highways, Streets and Roads` (109) |
| `info` | `21122-Local Road` (96), `21124-Cart Track` (12), `21121-Secondary Road` (1) |
| `dmg_src_name` | `Pleiades-1A-1B` (109) |
| `or_src_name` | `Pleiades-1A-1B` (58), `WorldView-3` (27), `Open Street Map` (24) |

## Provenance

From the EMS Rapid Mapping API record of EMSR750 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR750_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR750_AOI02_GRA_MONIT01_v1.zip`: AOI 02, Grading, monitoring 1, version 1
- `EMSR750_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR750_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR750_AOI05_GRA_PRODUCT_v2.zip`: AOI 05, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr750/emsr750-transportation/collection.json).
