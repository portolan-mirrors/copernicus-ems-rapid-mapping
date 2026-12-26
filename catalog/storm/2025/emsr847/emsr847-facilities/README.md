# EMSR847 Tropical Cyclone Melissa in the Caribbean: facilities

The facilities layers (`facilitiesA`, `facilitiesL`) of the Copernicus EMS Rapid Mapping activation [EMSR847](https://mapping.emergency.copernicus.eu/activations/EMSR847/), Tropical Cyclone Melissa in the Caribbean (Storm, Haiti, Cuba, Jamaica): 318 features from 16 product package(s), AOI 01 Kingston, 02 Portmore, 03 Morant Bay, 04 Fairy Hills, 13 Santiago de Cuba, 16 Big Woods, 19 Savanna la Mar, 21 Black River, 25 Jiguani, 32 St Anns Bay, 39 White House. Rows by `source_layer`: facilitiesA (283), facilitiesL (35). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR847. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR847] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr847-facilities.parquet` (GeoParquet), `emsr847-facilities.pmtiles` (tiles, layer `emsr847-facilities`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `damage_gra`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `facilitiesA` (283), `facilitiesL` (35) |
| `product_type` | `REF` (261), `GRA` (57) |
| `notation` | `Not Applicable` (318) |
| `det_method` | `Not Applicable` (265), `Photo-interpretation` (53) |
| `damage_gra` | `<null>` (261), `Possibly damaged` (26), `Damaged` (17), `Destroyed` (14) |
| `obj_type` | `24-Other Civil Engineering Works` (225), `215-Harbours, waterways, dams and other waterworks` (46), `23-Complex Constructions on Industrial Sites` (28), `22-Pipelines, Communication and Electricity Lines` (19) |
| `info` | `2412-Other sport and recreation constructions` (120), `2411-Sports grounds` (86), `21513-Breakwater` (32), `241-Sport and recreation constructions` (15) |
| `dmg_src_name` | `Not Applicable` (261), `Legion` (27), `WorldView-3` (12), `Pleiades Neo` (9) |
| `or_src_name` | `Open Street Map` (291), `ESRI World Imagery` (24), `WorldView-3` (3) |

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
- `EMSR847_AOI19_GRA_MONIT01_v1.zip`: AOI 19, Grading, monitoring 1, version 1
- `EMSR847_AOI19_GRA_PRODUCT_v1.zip`: AOI 19, Grading, first product, version 1
- `EMSR847_AOI21_GRA_PRODUCT_v1.zip`: AOI 21, Grading, first product, version 1
- `EMSR847_AOI25_GRA_PRODUCT_v1.zip`: AOI 25, Grading, first product, version 1
- `EMSR847_AOI32_GRA_MONIT01_v1.zip`: AOI 32, Grading, monitoring 1, version 1
- `EMSR847_AOI32_GRA_PRODUCT_v1.zip`: AOI 32, Grading, first product, version 1
- `EMSR847_AOI39_GRA_PRODUCT_v1.zip`: AOI 39, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2025/emsr847/emsr847-facilities/collection.json).
