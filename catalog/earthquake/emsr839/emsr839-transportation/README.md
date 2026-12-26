# EMSR839 Earthquake in Afghanistan: transportation

The transportation layers (`transportationL`, `transportationP`) of the Copernicus EMS Rapid Mapping activation [EMSR839](https://mapping.emergency.copernicus.eu/activations/EMSR839/), Earthquake in Afghanistan (Earthquake, Afghanistan): 2,950 features from 17 product package(s), AOI 01 Dona'i, 02 Babur, 05 Kuz Kunar, 06 Nakamora Park, 07 Bamba Kot, 08 Daruntah Dam, 09 Garangal, 10 Asadabad, 11 Chapa Dara, 12 Surdan park. Rows by `source_layer`: transportationL (2,887), transportationP (63). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR839. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR839] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr839-transportation.parquet` (GeoParquet), `emsr839-transportation.pmtiles` (tiles, layer `emsr839-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `damage_gra`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (2,887), `transportationP` (63) |
| `product_type` | `REF` (2,067), `GRA` (883) |
| `notation` | `Not Applicable` (2,950) |
| `det_method` | `Not Applicable` (1,991), `Photo-interpretation` (959) |
| `damage_gra` | `<null>` (2,067), `No visible damage` (440), `Not Analysed` (432), `Damaged` (7) |
| `obj_type` | `211-Highways, Streets and Roads` (2,887), `214-Bridges, Elevated Highways, Tunnels and Subways` (63) |
| `info` | `21122-Local Road` (2,198), `21124-Cart Track` (520), `21121-Secondary Road` (98), `2141-Bridges and elevated highways` (63) |
| `dmg_src_name` | `Not Applicable` (2,277), `Legion` (500), `WorldView-2` (81), `WorldView-3` (58) |
| `or_src_name` | `Open Street Map` (1,364), `ESRI World Imagery` (629), `WorldView-2` (418), `Legion` (287) |

## Provenance

From the EMS Rapid Mapping API record of EMSR839 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

- `EMSR839_AOI01_REF_PRODUCT_v1.zip`: AOI 01, Reference, first product, version 1
- `EMSR839_AOI02_REF_PRODUCT_v1.zip`: AOI 02, Reference, first product, version 1
- `EMSR839_AOI05_GRA_PRODUCT_v2.zip`: AOI 05, Grading, first product, version 2
- `EMSR839_AOI05_REF_PRODUCT_v1.zip`: AOI 05, Reference, first product, version 1
- `EMSR839_AOI06_REF_PRODUCT_v1.zip`: AOI 06, Reference, first product, version 1
- `EMSR839_AOI07_GRA_MONIT01_v2.zip`: AOI 07, Grading, monitoring 1, version 2
- `EMSR839_AOI07_REF_PRODUCT_v1.zip`: AOI 07, Reference, first product, version 1
- `EMSR839_AOI08_REF_PRODUCT_v1.zip`: AOI 08, Reference, first product, version 1
- `EMSR839_AOI09_GRA_PRODUCT_v1.zip`: AOI 09, Grading, first product, version 1
- `EMSR839_AOI09_REF_PRODUCT_v1.zip`: AOI 09, Reference, first product, version 1
- `EMSR839_AOI10_GRA_MONIT01_v1.zip`: AOI 10, Grading, monitoring 1, version 1
- `EMSR839_AOI10_GRA_PRODUCT_v1.zip`: AOI 10, Grading, first product, version 1
- `EMSR839_AOI10_REF_PRODUCT_v2.zip`: AOI 10, Reference, first product, version 2
- `EMSR839_AOI11_GRA_PRODUCT_v1.zip`: AOI 11, Grading, first product, version 1
- `EMSR839_AOI11_REF_PRODUCT_v2.zip`: AOI 11, Reference, first product, version 2
- `EMSR839_AOI12_GRA_PRODUCT_v2.zip`: AOI 12, Grading, first product, version 2
- `EMSR839_AOI12_REF_PRODUCT_v1.zip`: AOI 12, Reference, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr839/emsr839-transportation/collection.json).
