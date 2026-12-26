# EMSR934 Earthquake in Los Santos, Panama: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR934](https://mapping.emergency.copernicus.eu/activations/EMSR934/), Earthquake in Los Santos, Panama (Earthquake, Panama): 26 features from 5 product package(s), AOI 03 Santiago de Veraguas, 05 Tonosí, 06 Penonomé, 08 Llano de Piedras. Rows by `damage_gra`: Possibly damaged (10), Damaged (10), Destroyed (6). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR934. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR934] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr934-built-up.parquet` (GeoParquet), `emsr934-built-up.pmtiles` (tiles, layer `emsr934-built-up`), `styles/default.json`.

## Columns

33 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (26) |
| `product_type` | `GRA` (26) |
| `notation` | `Building point` (26) |
| `det_method` | `Photo-interpretation` (26) |
| `damage_gra` | `Possibly damaged` (10), `Damaged` (10), `Destroyed` (6) |
| `obj_type` | `995-Unclassified` (15), `12-Non-residential Buildings` (8), `11-Residential Buildings` (3) |
| `info` | `997-Not Applicable` (18), `1263-School, university and research buildings` (3), `1274-Other buildings not elsewhere classified` (2), `122-Office buildings` (1) |
| `dmg_src_name` | `Pleiades Neo` (12), `GeoEye-1` (8), `<null>` (6) |
| `or_src_name` | `ESRI World Imagery` (13), `Open Street Map` (8), `Overture` (5) |

## Provenance

From the EMS Rapid Mapping API record of EMSR934 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

- `EMSR934_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR934_AOI05_GRA_PRODUCT_v1.zip`: AOI 05, Grading, first product, version 1
- `EMSR934_AOI06_GRA_PRODUCT_v2.zip`: AOI 06, Grading, first product, version 2
- `EMSR934_AOI08_GRA_MONIT01_v1.zip`: AOI 08, Grading, monitoring 1, version 1
- `EMSR934_AOI08_GRA_PRODUCT_v1.zip`: AOI 08, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr934/emsr934-built-up/collection.json).
