# EMSR892 Wildfire in Andalusia, Spain: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR892](https://mapping.emergency.copernicus.eu/activations/EMSR892/), Wildfire in Andalusia, Spain (Wildfire, Spain; event 2026-07-09, activated 2026-07-10): 2,074 features from 1 product package(s), AOI 01 Los Gallardos. Rows by `damage_gra`: No visible damage (2,074). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR892. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR892] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr892-transportation.parquet` (GeoParquet), `emsr892-transportation.pmtiles` (tiles, layer `emsr892-transportation`), `styles/default.json`.

## Columns

33 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (2,074) |
| `product_type` | `GRA` (2,074) |
| `notation` | `Not Applicable` (2,074) |
| `det_method` | `Not Applicable` (2,074) |
| `damage_gra` | `No visible damage` (2,074) |
| `obj_type` | `211-Highways, Streets and Roads` (2,073), `213-Airfield` (1) |
| `info` | `21122-Local Road` (957), `21124-Cart Track` (924), `2111-Highways` (129), `21120-Primary Road` (60) |
| `dmg_src_name` | `Legion` (2,074) |
| `or_src_name` | `Open Street Map` (2,074) |

## Provenance

From the EMS Rapid Mapping API record of EMSR892 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr892/emsr892-transportation/collection.json).
