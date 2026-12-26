# EMSR791 Snowfall impact in Guria, Georgia: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR791](https://mapping.emergency.copernicus.eu/activations/EMSR791/), Snowfall impact in Guria, Georgia (Other, Georgia): 4,421 features from 6 product package(s), AOI 01 Sakavia, 02 Dzimiti, 03 Okroskedi, 04 Ozurgeti, 05 Lanchkhuti, 06 Chokhatauri. Rows by `damage_gra`: Damaged (1,728), No visible damage (1,460), Destroyed (981), and 2 more values (252 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR791. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR791] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr791-transportation.parquet` (GeoParquet), `emsr791-transportation.pmtiles` (tiles, layer `emsr791-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (4,421) |
| `product_type` | `GRA` (4,421) |
| `notation` | `Not Applicable` (4,421) |
| `det_method` | `Photo-interpretation` (3,854), `Not Applicable` (567) |
| `damage_gra` | `Damaged` (1,728), `No visible damage` (1,460), `Destroyed` (981), `Possibly damaged` (251) |
| `obj_type` | `211-Highways, Streets and Roads` (4,372), `212-Railways` (49) |
| `info` | `21122-Local Road` (2,626), `21124-Cart Track` (1,029), `21120-Primary Road` (582), `21121-Secondary Road` (80) |
| `dmg_src_name` | `Pleiades-1A-1B` (2,654), `GeoEye-1` (1,767) |
| `or_src_name` | `Open Street Map` (4,419), `GeoEye-1` (2) |

## Provenance

From the EMS Rapid Mapping API record of EMSR791 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

- `EMSR791_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR791_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR791_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR791_AOI04_GRA_PRODUCT_v2.zip`: AOI 04, Grading, first product, version 2
- `EMSR791_AOI05_GRA_PRODUCT_v1.zip`: AOI 05, Grading, first product, version 1
- `EMSR791_AOI06_GRA_PRODUCT_v1.zip`: AOI 06, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/other/emsr791/emsr791-transportation/collection.json).
