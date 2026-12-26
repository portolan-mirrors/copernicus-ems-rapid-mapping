# EMSR702 Tropical Cyclone LOLA in Vanuatu and Solomon Islands: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR702](https://mapping.emergency.copernicus.eu/activations/EMSR702/), Tropical Cyclone LOLA in Vanuatu and Solomon Islands (Storm, Vanuatu): 9,484 features from 12 product package(s), AOI 02 Walarano, 03 Tikopia, 04 Utupua, 05 Nendo, 08 Maewo, 10 Leviamp, 12 Lakatori, 13 Pentecoste, 14 Ambrym. Rows by `damage_gra`: Possibly damaged (4,572), Destroyed (3,015), Damaged (1,897). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR702. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR702] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr702-built-up.parquet` (GeoParquet), `emsr702-built-up.pmtiles` (tiles, layer `emsr702-built-up`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (9,484) |
| `product_type` | `GRA` (9,484) |
| `notation` | `Building point` (9,484) |
| `det_method` | `Photo-interpretation` (9,400), `Not Applicable` (84) |
| `damage_gra` | `Possibly damaged` (4,572), `Destroyed` (3,015), `Damaged` (1,897) |
| `obj_type` | `11-Residential Buildings` (8,918), `995-Unclassified` (327), `12-Non-residential Buildings` (239) |
| `info` | `997-Not Applicable` (9,245), `127-Other non-residential buildings` (232), `1272-Buildings used as places of worship and for religious activities` (3), `123-Wholesale and retail trade buildings` (2) |
| `dmg_src_name` | `Pleiades-1A-1B` (7,033), `WorldView-2` (2,106), `Pleiades Neo` (237), `Pleiades-Neo` (62) |
| `or_src_name` | `Pleiades-1A-1B` (6,518), `Open Street Map` (2,733), `WorldView-2` (109), `Pleiades Neo` (54) |

## Provenance

From the EMS Rapid Mapping API record of EMSR702 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR702_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR702_AOI03_GRA_MONIT01_v3.zip`: AOI 03, Grading, monitoring 1, version 3
- `EMSR702_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR702_AOI05_GRA_MONIT01_v2.zip`: AOI 05, Grading, monitoring 1, version 2
- `EMSR702_AOI05_GRA_PRODUCT_v2.zip`: AOI 05, Grading, first product, version 2
- `EMSR702_AOI08_GRA_PRODUCT_v1.zip`: AOI 08, Grading, first product, version 1
- `EMSR702_AOI10_GRA_PRODUCT_v2.zip`: AOI 10, Grading, first product, version 2
- `EMSR702_AOI12_GRA_PRODUCT_v1.zip`: AOI 12, Grading, first product, version 1
- `EMSR702_AOI13_GRA_MONIT01_v1.zip`: AOI 13, Grading, monitoring 1, version 1
- `EMSR702_AOI13_GRA_PRODUCT_v2.zip`: AOI 13, Grading, first product, version 2
- `EMSR702_AOI14_GRA_MONIT01_v1.zip`: AOI 14, Grading, monitoring 1, version 1
- `EMSR702_AOI14_GRA_PRODUCT_v2.zip`: AOI 14, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2023/emsr702/emsr702-built-up/collection.json).
