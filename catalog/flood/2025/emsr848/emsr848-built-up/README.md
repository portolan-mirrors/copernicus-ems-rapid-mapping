# EMSR848 Flood in central Viet Nam: built-up areas and damage

The built-up areas and damage layers (`builtUpP`, `builtUpA`) of the Copernicus EMS Rapid Mapping activation [EMSR848](https://mapping.emergency.copernicus.eu/activations/EMSR848/), Flood in central Viet Nam (Flood, Viet Nam): 39,415 features from 12 product package(s), AOI 02 Tam Ky, 03 Da Nang, 05 West Hue, 06 East Hue, 08 Ap Phù Le, 09 Huong So, 10 Phu Ngan, 11 Quang Thai, 12 Duong No, 13 Thuy Luong, 14 Loc An, 15 Vinh Phu. Rows by `damage_gra`: null on 13,039; Possibly damaged (17,080), Damaged (9,244), Destroyed (52). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR848. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR848] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr848-built-up.parquet` (GeoParquet), `emsr848-built-up.pmtiles` (tiles, layer `emsr848-built-up`), `styles/default.json`.

## Columns

32 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `real`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (26,376), `builtUpA` (13,039) |
| `product_type` | `GRA` (26,376), `REF` (13,039) |
| `notation` | `Building point` (26,376), `Building block` (13,039) |
| `det_method` | `Not Applicable` (14,016), `Semi-automatic extraction` (13,914), `Photo-interpretation` (11,485) |
| `damage_gra` | `Possibly damaged` (17,080), `<null>` (13,039), `Damaged` (9,244), `Destroyed` (52) |
| `obj_type` | `11-Residential Buildings` (37,313), `995-Unclassified` (1,381), `12-Non-residential Buildings` (721) |
| `info` | `997-Not Applicable` (38,805), `127-Other non-residential buildings` (192), `1280-Cemetery` (168), `1251-Industrial buildings` (86) |
| `dmg_src_name` | `Legion` (24,819), `Not Applicable` (13,039), `GeoEye-1` (845), `WorldView-2` (712) |
| `or_src_name` | `Legion` (14,096), `Open Street Map` (11,413), `SPOT-6-7` (8,573), `Overture` (3,181) |

## Provenance

From the EMS Rapid Mapping API record of EMSR848 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR848_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR848_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR848_AOI05_REF_PRODUCT_v1.zip`: AOI 05, Reference, first product, version 1
- `EMSR848_AOI06_REF_PRODUCT_v1.zip`: AOI 06, Reference, first product, version 1
- `EMSR848_AOI08_GRA_PRODUCT_v1.zip`: AOI 08, Grading, first product, version 1
- `EMSR848_AOI09_GRA_PRODUCT_v1.zip`: AOI 09, Grading, first product, version 1
- `EMSR848_AOI10_GRA_PRODUCT_v1.zip`: AOI 10, Grading, first product, version 1
- `EMSR848_AOI11_GRA_PRODUCT_v1.zip`: AOI 11, Grading, first product, version 1
- `EMSR848_AOI12_GRA_PRODUCT_v1.zip`: AOI 12, Grading, first product, version 1
- `EMSR848_AOI13_GRA_PRODUCT_v1.zip`: AOI 13, Grading, first product, version 1
- `EMSR848_AOI14_GRA_PRODUCT_v1.zip`: AOI 14, Grading, first product, version 1
- `EMSR848_AOI15_GRA_PRODUCT_v1.zip`: AOI 15, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr848/emsr848-built-up/collection.json).
