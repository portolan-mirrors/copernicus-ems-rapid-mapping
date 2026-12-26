# EMSR934 Earthquake in Los Santos, Panama: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR934](https://mapping.emergency.copernicus.eu/activations/EMSR934/), Earthquake in Los Santos, Panama (Earthquake, Panama): 3,477 features from 5 product package(s), AOI 03 Santiago de Veraguas, 05 Tonosí, 06 Penonomé, 08 Llano de Piedras. Rows by `damage_gra`: No visible damage (3,369), Not Analysed (108). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR934. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR934] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr934-transportation.parquet` (GeoParquet), `emsr934-transportation.pmtiles` (tiles, layer `emsr934-transportation`), `styles/default.json`.

## Columns

33 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (3,477) |
| `product_type` | `GRA` (3,477) |
| `notation` | `Not Applicable` (3,477) |
| `det_method` | `Photo-interpretation` (3,369), `Not Applicable` (108) |
| `damage_gra` | `No visible damage` (3,369), `Not Analysed` (108) |
| `obj_type` | `211-Highways, Streets and Roads` (3,476), `213-Airfield` (1) |
| `info` | `21122-Local Road` (2,853), `21120-Primary Road` (193), `2111-Highways` (182), `21124-Cart Track` (168) |
| `dmg_src_name` | `GeoEye-1` (2,240), `Pleiades Neo` (1,101), `Not Applicable` (108), `<null>` (28) |
| `or_src_name` | `Open Street Map` (3,477) |

## Provenance

From the EMS Rapid Mapping API record of EMSR934 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

- `EMSR934_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR934_AOI05_GRA_PRODUCT_v1.zip`: AOI 05, Grading, first product, version 1
- `EMSR934_AOI06_GRA_PRODUCT_v2.zip`: AOI 06, Grading, first product, version 2
- `EMSR934_AOI08_GRA_MONIT01_v1.zip`: AOI 08, Grading, monitoring 1, version 1
- `EMSR934_AOI08_GRA_PRODUCT_v1.zip`: AOI 08, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr934/emsr934-transportation/collection.json).
