# EMSR925 Wildfire in Segorbe, Spain: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR925](https://mapping.emergency.copernicus.eu/activations/EMSR925/), Wildfire in Segorbe, Spain (Wildfire, Spain; event 2026-08-20, activated 2026-08-21): 769 features from 1 product package(s), AOI 01 Gátova. Rows by `damage_gra`: No visible damage (653), Not Analysed (116). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR925. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR925] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr925-transportation.parquet` (GeoParquet), `emsr925-transportation.pmtiles` (tiles, layer `emsr925-transportation`), `styles/default.json`.

## Columns

33 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (769) |
| `product_type` | `GRA` (769) |
| `notation` | `Not Applicable` (769) |
| `det_method` | `Not Applicable` (769) |
| `damage_gra` | `No visible damage` (653), `Not Analysed` (116) |
| `obj_type` | `211-Highways, Streets and Roads` (768), `212-Railways` (1) |
| `info` | `21124-Cart Track` (607), `21122-Local Road` (126), `21120-Primary Road` (19), `2111-Highways` (16) |
| `dmg_src_name` | `SPOT-6-7` (769) |
| `or_src_name` | `Open Street Map` (769) |

## Provenance

From the EMS Rapid Mapping API record of EMSR925 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr925/emsr925-transportation/collection.json).
