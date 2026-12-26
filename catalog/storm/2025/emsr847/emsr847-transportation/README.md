# EMSR847 Tropical Cyclone Melissa in the Caribbean: transportation

The transportation layers (`transportationL`, `transportationA`, `transportationP`) of the Copernicus EMS Rapid Mapping activation [EMSR847](https://mapping.emergency.copernicus.eu/activations/EMSR847/), Tropical Cyclone Melissa in the Caribbean (Storm, Haiti, Cuba, Jamaica): 81,168 features from 46 product package(s), AOI 01 Kingston, 02 Portmore, 03 Morant Bay, 04 Fairy Hills, 13 Santiago de Cuba, 16 Big Woods, 17 Bull Savanna, 18 Montego Bay, 19 Savanna la Mar, 20 Negril, 21 Black River, 23 Bayamo, 24 Holguin, 25 Jiguani, 26 Arlington, 27 Santa Cruz, 28 Top Hill, 29 Bartons, 30 Darliston, 31 Albert Town, 32 St Anns Bay, 33 Gayle, 34 Port Antonio, 35 Mandeville, 36 Orange Bay, 37 Pondside, 38 Belmont, 39 White House. Rows by `damage_gra`: null on 16,163; No visible damage (51,276), Not Analysed (9,766), Possibly damaged (3,354), and 2 more values (609 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR847. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR847] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr847-transportation.parquet` (GeoParquet), `emsr847-transportation.pmtiles` (tiles, layer `emsr847-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `damage_gra`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (81,148), `transportationA` (11), `transportationP` (9) |
| `product_type` | `GRA` (65,005), `REF` (16,163) |
| `notation` | `Not Applicable` (81,034), `500` (134) |
| `det_method` | `Photo-interpretation` (53,102), `Not Applicable` (28,066) |
| `damage_gra` | `No visible damage` (51,276), `<null>` (16,163), `Not Analysed` (9,766), `Possibly damaged` (3,354) |
| `obj_type` | `211-Highways, Streets and Roads` (80,347), `212-Railways` (722), `213-Airfield` (69), `215-Harbours, waterways, dams and other waterworksÂ ` (ends with U+00A0) (12) |
| `info` | `21122-Local Road` (63,934), `21124-Cart Track` (9,046), `21120-Primary Road` (3,671), `21121-Secondary Road` (2,492) |
| `dmg_src_name` | `Not Applicable` (19,619), `Pleiades Neo` (16,630), `Pleiades-1A-1B` (15,663), `WorldView-3` (12,396) |
| `or_src_name` | `Open Street Map` (75,458), `WorldView-3` (5,640), `ESRI World Imagery` (23), `Pleiades-1A-1B` (20) |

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

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2025/emsr847/emsr847-transportation/collection.json).
