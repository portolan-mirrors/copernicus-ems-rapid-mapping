# EMSR882 Earthquake in the southern Philippines: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR882](https://mapping.emergency.copernicus.eu/activations/EMSR882/), Earthquake in the southern Philippines (Earthquake, Philippines): 3,068 features from 3 product package(s), AOI 01 Maasim, 02 Kiamba, 03 Calumpang. Rows by `damage_gra`: No visible damage (3,003), Not Analysed (65). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR882. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR882] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr882-transportation.parquet` (GeoParquet), `emsr882-transportation.pmtiles` (tiles, layer `emsr882-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (3,068) |
| `product_type` | `GRA` (3,068) |
| `notation` | `Not Applicable` (3,068) |
| `det_method` | `Photo-interpretation` (3,003), `Not Applicable` (65) |
| `damage_gra` | `No visible damage` (3,003), `Not Analysed` (65) |
| `obj_type` | `211-Highways, Streets and Roads` (3,068) |
| `info` | `21122-Local Road` (2,818), `21124-Cart Track` (214), `21120-Primary Road` (35), `21121-Secondary Road` (1) |
| `dmg_src_name` | `Legion` (2,911), `WorldView-3` (92), `Not Applicable` (65) |
| `or_src_name` | `Open Street Map` (3,054), `Pleiades Neo` (14) |

## Provenance

From the EMS Rapid Mapping API record of EMSR882 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

- `EMSR882_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR882_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR882_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr882/emsr882-transportation/collection.json).
