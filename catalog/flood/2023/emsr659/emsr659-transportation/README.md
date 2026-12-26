# EMSR659 Flood in Emilia-Romagna, Italy: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR659](https://mapping.emergency.copernicus.eu/activations/EMSR659/), Flood in Emilia-Romagna, Italy (Flood, Italy): 272 features from 7 product package(s), AOI 01 Spazzate-Sassatelli, 02 Lamone-Faenza, 03 Bagnacavallo, 04 Idice-Molinella, 05 Modigliana, 06 Fontanelice, 07 Pianoro. Rows by `damage_gra`: Possibly damaged (220), Damaged (46), Destroyed (6). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR659. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR659] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr659-transportation.parquet` (GeoParquet), `emsr659-transportation.pmtiles` (tiles, layer `emsr659-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (272) |
| `product_type` | `GRA` (272) |
| `notation` | `Not Applicable` (272) |
| `det_method` | `Photo-interpretation` (254), `Not Applicable` (18) |
| `damage_gra` | `Possibly damaged` (220), `Damaged` (46), `Destroyed` (6) |
| `obj_type` | `211-Highways, Streets and Roads` (267), `212-Railways` (4), `213-Airfield` (1) |
| `info` | `21124-Cart Track` (187), `21122-Local Road` (59), `21121-Secondary Road` (17), `21120-Primary Road` (4) |
| `dmg_src_name` | `Aerial Imagery` (227), `Pleiades-1A-1B` (27), `Not Applicable` (18) |
| `or_src_name` | `Open Street Map` (238), `ESRI World Imagery` (34) |

## Provenance

From the EMS Rapid Mapping API record of EMSR659 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR659_AOI01_GRA_PRODUCT_v2.zip`: AOI 01, Grading, first product, version 2
- `EMSR659_AOI02_GRA_PRODUCT_v2.zip`: AOI 02, Grading, first product, version 2
- `EMSR659_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR659_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR659_AOI05_GRA_PRODUCT_v2.zip`: AOI 05, Grading, first product, version 2
- `EMSR659_AOI06_GRA_PRODUCT_v1.zip`: AOI 06, Grading, first product, version 1
- `EMSR659_AOI07_GRA_PRODUCT_v1.zip`: AOI 07, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr659/emsr659-transportation/collection.json).
