# EMSR882 Earthquake in the southern Philippines: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR882](https://mapping.emergency.copernicus.eu/activations/EMSR882/), Earthquake in the southern Philippines (Earthquake, Philippines): 107 features from 3 product package(s), AOI 01 Maasim, 02 Kiamba, 03 Calumpang. Rows by `damage_gra`: Possibly damaged (74), Damaged (25), Destroyed (8). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR882. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR882] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr882-built-up.parquet` (GeoParquet), `emsr882-built-up.pmtiles` (tiles, layer `emsr882-built-up`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (107) |
| `product_type` | `GRA` (107) |
| `notation` | `Building point` (107) |
| `det_method` | `Photo-interpretation` (107) |
| `damage_gra` | `Possibly damaged` (74), `Damaged` (25), `Destroyed` (8) |
| `obj_type` | `11-Residential Buildings` (100), `12-Non-residential Buildings` (7) |
| `info` | `997-Not Applicable` (100), `127-Other non-residential buildings` (7) |
| `dmg_src_name` | `Legion` (89), `WorldView-3` (18) |
| `or_src_name` | `Overture` (55), `Pleiades Neo` (24), `Open Street Map` (19), `WorldView-3` (5) |

## Provenance

From the EMS Rapid Mapping API record of EMSR882 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

- `EMSR882_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR882_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR882_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr882/emsr882-built-up/collection.json).
