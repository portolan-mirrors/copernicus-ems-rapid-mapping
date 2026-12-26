# EMSR914 Wildfire in Serbia: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR914](https://mapping.emergency.copernicus.eu/activations/EMSR914/), Wildfire in Serbia (Wildfire, Serbia): 12 features from 2 product package(s), AOI 02 Kovin-Deliblato Sands, 04 Lukovo. Rows by `damage_gra`: Possibly damaged (12). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR914. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR914] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr914-built-up.parquet` (GeoParquet), `emsr914-built-up.pmtiles` (tiles, layer `emsr914-built-up`), `styles/default.json`.

## Columns

33 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (12) |
| `product_type` | `GRA` (12) |
| `notation` | `Building point` (12) |
| `det_method` | `Photo-interpretation` (12) |
| `damage_gra` | `Possibly damaged` (12) |
| `obj_type` | `11-Residential Buildings` (7), `995-Unclassified` (5) |
| `info` | `997-Not Applicable` (12) |
| `dmg_src_name` | `GeoSat-2` (7), `Legion` (5) |
| `or_src_name` | `GeoSat-2` (7), `Open Street Map` (3), `SPOT-6-7` (2) |

## Provenance

From the EMS Rapid Mapping API record of EMSR914 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR914_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR914_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1

Not mirrored (the backend answered an error): `EMSR914_AOI01_GRA_PRODUCT_v2.zip`.

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr914/emsr914-built-up/collection.json).
