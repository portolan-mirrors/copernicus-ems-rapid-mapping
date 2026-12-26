# EMSR782 Earthquake in Vanuatu: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR782](https://mapping.emergency.copernicus.eu/activations/EMSR782/), Earthquake in Vanuatu (Earthquake, Vanuatu): 2,132 features from 3 product package(s), AOI 01 Port Vila, 03 Rentapao, 05 Eton. Rows by `damage_gra`: No visible damage (1,804), Not Analysed (319), Damaged (5), and 2 more values (4 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR782. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR782] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr782-transportation.parquet` (GeoParquet), `emsr782-transportation.pmtiles` (tiles, layer `emsr782-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (2,132) |
| `product_type` | `GRA` (2,132) |
| `notation` | `Not Applicable` (2,132) |
| `det_method` | `Photo-interpretation` (1,544), `Not Applicable` (588) |
| `damage_gra` | `No visible damage` (1,804), `Not Analysed` (319), `Damaged` (5), `Possibly damaged` (3) |
| `obj_type` | `211-Highways, Streets and Roads` (2,128), `213-Airfield` (4) |
| `info` | `21122-Local Road` (1,292), `21124-Cart Track` (718), `21121-Secondary Road` (99), `21120-Primary Road` (19) |
| `dmg_src_name` | `Pleiades Neo` (1,883), `GeoEye-1` (167), `Pleiades-1A-1B` (63), `Not Applicable` (19) |
| `or_src_name` | `Open Street Map` (2,125), `Pleiades Neo` (7) |

## Provenance

From the EMS Rapid Mapping API record of EMSR782 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

- `EMSR782_AOI01_GRA_PRODUCT_v2.zip`: AOI 01, Grading, first product, version 2
- `EMSR782_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR782_AOI05_GRA_PRODUCT_v1.zip`: AOI 05, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr782/emsr782-transportation/collection.json).
