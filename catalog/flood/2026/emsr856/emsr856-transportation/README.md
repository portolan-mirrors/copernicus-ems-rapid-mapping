# EMSR856 Flood in  Albania and Montenegro: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR856](https://mapping.emergency.copernicus.eu/activations/EMSR856/), Flood in  Albania and Montenegro (Flood, Albania, Montenegro): 13,304 features from 8 product package(s), AOI 03 Balldren, 04 Fusje-Mamurrass, 06 Bishan, 09 Durres City, 10 Sukth, 11 Buna River South, 12 Buna River North, 13 Golubovci. Rows by `damage_gra`: No visible damage (12,185), Possibly damaged (941), Not Analysed (157), and 1 more values (21 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR856. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR856] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr856-transportation.parquet` (GeoParquet), `emsr856-transportation.pmtiles` (tiles, layer `emsr856-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (13,304) |
| `product_type` | `GRA` (13,304) |
| `notation` | `Not Applicable` (13,304) |
| `det_method` | `Photo-interpretation` (10,217), `Automatic extraction` (1,764), `Not Applicable` (1,323) |
| `damage_gra` | `No visible damage` (12,185), `Possibly damaged` (941), `Not Analysed` (157), `Damaged` (21) |
| `obj_type` | `211-Highways, Streets and Roads` (13,212), `212-Railways` (56), `213-Airfield` (35), `215-Harbours, waterways, dams and other waterworksÂ ` (ends with U+00A0) (1) |
| `info` | `21122-Local Road` (10,064), `21124-Cart Track` (2,015), `21120-Primary Road` (648), `2111-Highways` (254) |
| `dmg_src_name` | `WorldView-2` (10,762), `Pleiades-1A-1B` (1,288), `Legion` (1,254) |
| `or_src_name` | `Open Street Map` (13,304) |

## Provenance

From the EMS Rapid Mapping API record of EMSR856 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR856_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR856_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR856_AOI06_GRA_PRODUCT_v1.zip`: AOI 06, Grading, first product, version 1
- `EMSR856_AOI09_GRA_PRODUCT_v1.zip`: AOI 09, Grading, first product, version 1
- `EMSR856_AOI10_GRA_PRODUCT_v1.zip`: AOI 10, Grading, first product, version 1
- `EMSR856_AOI11_GRA_PRODUCT_v1.zip`: AOI 11, Grading, first product, version 1
- `EMSR856_AOI12_GRA_PRODUCT_v1.zip`: AOI 12, Grading, first product, version 1
- `EMSR856_AOI13_GRA_PRODUCT_v1.zip`: AOI 13, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr856/emsr856-transportation/collection.json).
