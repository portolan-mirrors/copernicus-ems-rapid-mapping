# EMSR816 Wildfire in Albania: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR816](https://mapping.emergency.copernicus.eu/activations/EMSR816/), Wildfire in Albania (Wildfire, Albania): 453 features from 2 product package(s), AOI 01 Gure Lure, 02 Dukat. Rows by `damage_gra`: No visible damage (450), Possibly damaged (3). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR816. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR816] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr816-transportation.parquet` (GeoParquet), `emsr816-transportation.pmtiles` (tiles, layer `emsr816-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (453) |
| `product_type` | `GRA` (453) |
| `notation` | `Not Applicable` (453) |
| `det_method` | `Photo-interpretation` (453) |
| `damage_gra` | `No visible damage` (450), `Possibly damaged` (3) |
| `obj_type` | `211-Highways, Streets and Roads` (453) |
| `info` | `21122-Local Road` (258), `21124-Cart Track` (180), `21120-Primary Road` (13), `21121-Secondary Road` (2) |
| `dmg_src_name` | `SPOT-6-7` (279), `Pleiades-1A-1B` (174) |
| `or_src_name` | `Open Street Map` (453) |

## Provenance

From the EMS Rapid Mapping API record of EMSR816 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR816_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR816_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr816/emsr816-transportation/collection.json).
