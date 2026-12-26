# EMSR847 Tropical Cyclone Melissa in the Caribbean: built-up areas and damage

The built-up areas and damage layers (`builtUpP`, `builtUpA`) of the Copernicus EMS Rapid Mapping activation [EMSR847](https://mapping.emergency.copernicus.eu/activations/EMSR847/), Tropical Cyclone Melissa in the Caribbean (Storm, Haiti, Cuba, Jamaica): 98,002 features from 46 product package(s), AOI 01 Kingston, 02 Portmore, 03 Morant Bay, 04 Fairy Hills, 13 Santiago de Cuba, 16 Big Woods, 17 Bull Savanna, 18 Montego Bay, 19 Savanna la Mar, 20 Negril, 21 Black River, 23 Bayamo, 24 Holguin, 25 Jiguani, 26 Arlington, 27 Santa Cruz, 28 Top Hill, 29 Bartons, 30 Darliston, 31 Albert Town, 32 St Anns Bay, 33 Gayle, 34 Port Antonio, 35 Mandeville, 36 Orange Bay, 37 Pondside, 38 Belmont, 39 White House. Rows by `damage_gra`: null on 24,696; Damaged (30,883), Possibly damaged (26,865), Destroyed (15,558). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR847. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR847] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr847-built-up.parquet` (GeoParquet), `emsr847-built-up.pmtiles` (tiles, layer `emsr847-built-up`), `styles/default.json`.

## Columns

32 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `real`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `damage_gra`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (88,985), `builtUpA` (9,017) |
| `product_type` | `GRA` (73,306), `REF` (24,696) |
| `notation` | `Building point` (88,985), `Building block` (9,016), `Not Applicable` (1) |
| `det_method` | `Photo-interpretation` (74,141), `Not Applicable` (20,234), `Semi-automatic extraction` (3,627) |
| `damage_gra` | `Damaged` (30,883), `Possibly damaged` (26,865), `<null>` (24,696), `Destroyed` (15,558) |
| `obj_type` | `11-Residential Buildings` (62,117), `995-Unclassified` (27,702), `12-Non-residential Buildings` (8,183) |
| `info` | `997-Not Applicable` (89,818), `127-Other non-residential buildings` (5,644), `1274-Other buildings not elsewhere classified` (900), `1251-Industrial buildings` (437) |
| `dmg_src_name` | `GeoEye-1` (26,201), `Not Applicable` (24,696), `Legion` (23,436), `Pleiades-1A-1B` (14,448) |
| `or_src_name` | `Open Street Map` (69,593), `ESRI World Imagery` (12,540), `WorldView-3` (8,164), `GeoEye-1` (3,730) |

## Provenance

From the EMS Rapid Mapping API record of EMSR847 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR847_AOI01_REF_PRODUCT_v1.zip`: AOI 01, Reference, first product, version 1
- `EMSR847_AOI02_REF_PRODUCT_v1.zip`: AOI 02, Reference, first product, version 1
- `EMSR847_AOI03_REF_PRODUCT_v1.zip`: AOI 03, Reference, first product, version 1
- `EMSR847_AOI04_REF_PRODUCT_v1.zip`: AOI 04, Reference, first product, version 1
- `EMSR847_AOI13_GRA_MONIT01_v1.zip`: AOI 13, Grading, monitoring 1, version 1
- `EMSR847_AOI13_GRA_PRODUCT_v1.zip`: AOI 13, Grading, first product, version 1
- `EMSR847_AOI16_GRA_MONIT01_v1.zip`: AOI 16, Grading, monitoring 1, version 1
- `EMSR847_AOI16_GRA_MONIT02_v1.zip`: AOI 16, Grading, monitoring 2, version 1
- `EMSR847_AOI16_GRA_PRODUCT_v1.zip`: AOI 16, Grading, first product, version 1
- `EMSR847_AOI17_GRA_MONIT01_v2.zip`: AOI 17, Grading, monitoring 1, version 2
- `EMSR847_AOI17_GRA_MONIT02_v1.zip`: AOI 17, Grading, monitoring 2, version 1
- `EMSR847_AOI17_GRA_PRODUCT_v1.zip`: AOI 17, Grading, first product, version 1
- `EMSR847_AOI18_GRA_MONIT01_v1.zip`: AOI 18, Grading, monitoring 1, version 1
- `EMSR847_AOI18_GRA_PRODUCT_v1.zip`: AOI 18, Grading, first product, version 1
- `EMSR847_AOI19_GRA_MONIT01_v1.zip`: AOI 19, Grading, monitoring 1, version 1
- `EMSR847_AOI19_GRA_PRODUCT_v1.zip`: AOI 19, Grading, first product, version 1
- `EMSR847_AOI20_GRA_MONIT01_v2.zip`: AOI 20, Grading, monitoring 1, version 2
- `EMSR847_AOI20_GRA_MONIT02_v1.zip`: AOI 20, Grading, monitoring 2, version 1
- `EMSR847_AOI20_GRA_PRODUCT_v1.zip`: AOI 20, Grading, first product, version 1
- `EMSR847_AOI21_GRA_PRODUCT_v1.zip`: AOI 21, Grading, first product, version 1
- `EMSR847_AOI23_GRA_PRODUCT_v1.zip`: AOI 23, Grading, first product, version 1
- `EMSR847_AOI24_GRA_MONIT01_v1.zip`: AOI 24, Grading, monitoring 1, version 1
- `EMSR847_AOI24_GRA_PRODUCT_v1.zip`: AOI 24, Grading, first product, version 1
- `EMSR847_AOI25_GRA_PRODUCT_v1.zip`: AOI 25, Grading, first product, version 1
- `EMSR847_AOI26_GRA_MONIT01_v1.zip`: AOI 26, Grading, monitoring 1, version 1
- `EMSR847_AOI26_GRA_MONIT02_v1.zip`: AOI 26, Grading, monitoring 2, version 1
- `EMSR847_AOI26_GRA_PRODUCT_v1.zip`: AOI 26, Grading, first product, version 1
- `EMSR847_AOI27_GRA_MONIT01_v1.zip`: AOI 27, Grading, monitoring 1, version 1
- `EMSR847_AOI27_GRA_PRODUCT_v2.zip`: AOI 27, Grading, first product, version 2
- `EMSR847_AOI28_GRA_PRODUCT_v2.zip`: AOI 28, Grading, first product, version 2
- `EMSR847_AOI29_GRA_MONIT01_v1.zip`: AOI 29, Grading, monitoring 1, version 1
- `EMSR847_AOI29_GRA_PRODUCT_v1.zip`: AOI 29, Grading, first product, version 1
- `EMSR847_AOI30_GRA_MONIT01_v1.zip`: AOI 30, Grading, monitoring 1, version 1
- `EMSR847_AOI30_GRA_PRODUCT_v1.zip`: AOI 30, Grading, first product, version 1
- `EMSR847_AOI31_GRA_MONIT01_v1.zip`: AOI 31, Grading, monitoring 1, version 1
- `EMSR847_AOI31_GRA_PRODUCT_v1.zip`: AOI 31, Grading, first product, version 1
- `EMSR847_AOI32_GRA_MONIT01_v1.zip`: AOI 32, Grading, monitoring 1, version 1
- `EMSR847_AOI32_GRA_PRODUCT_v1.zip`: AOI 32, Grading, first product, version 1
- `EMSR847_AOI33_GRA_PRODUCT_v1.zip`: AOI 33, Grading, first product, version 1
- `EMSR847_AOI34_GRA_PRODUCT_v1.zip`: AOI 34, Grading, first product, version 1
- `EMSR847_AOI35_GRA_PRODUCT_v1.zip`: AOI 35, Grading, first product, version 1
- `EMSR847_AOI36_GRA_PRODUCT_v1.zip`: AOI 36, Grading, first product, version 1
- `EMSR847_AOI37_GRA_MONIT01_v1.zip`: AOI 37, Grading, monitoring 1, version 1
- `EMSR847_AOI37_GRA_PRODUCT_v1.zip`: AOI 37, Grading, first product, version 1
- `EMSR847_AOI38_GRA_PRODUCT_v1.zip`: AOI 38, Grading, first product, version 1
- `EMSR847_AOI39_GRA_PRODUCT_v1.zip`: AOI 39, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2025/emsr847/emsr847-built-up/collection.json).
