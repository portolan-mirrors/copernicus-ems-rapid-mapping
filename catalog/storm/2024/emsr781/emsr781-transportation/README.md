# EMSR781 Tropical Cyclone CHIDO in Mozambique: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR781](https://mapping.emergency.copernicus.eu/activations/EMSR781/), Tropical Cyclone CHIDO in Mozambique (Storm, Mozambique): 1,064 features from 7 product package(s), AOI 03 Metuge, 04 Mieze, 05 Mecufi, 06 Chiure, 07 Namapa, 08 Lurio, 09 Odinepa. Rows by `damage_gra`: No visible damage (777), Possibly damaged (97), Not Analysed (90), and 2 more values (100 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR781. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR781] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr781-transportation.parquet` (GeoParquet), `emsr781-transportation.pmtiles` (tiles, layer `emsr781-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (1,064) |
| `product_type` | `GRA` (1,064) |
| `notation` | `Not Applicable` (1,064) |
| `det_method` | `Photo-interpretation` (900), `Not Applicable` (164) |
| `damage_gra` | `No visible damage` (777), `Possibly damaged` (97), `Not Analysed` (90), `Damaged` (89) |
| `obj_type` | `211-Highways, Streets and Roads` (1,063), `213-Airfield` (1) |
| `info` | `21124-Cart Track` (520), `21122-Local Road` (467), `21121-Secondary Road` (64), `2111-Highways` (12) |
| `dmg_src_name` | `GeoEye-1` (623), `WorldView-3` (246), `Pleiades Neo` (91), `Not Applicable` (54) |
| `or_src_name` | `Open Street Map` (948), `ESRI World Imagery` (105), `WorldView-3` (11) |

## Provenance

From the EMS Rapid Mapping API record of EMSR781 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR781_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR781_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR781_AOI05_GRA_PRODUCT_v2.zip`: AOI 05, Grading, first product, version 2
- `EMSR781_AOI06_GRA_PRODUCT_v1.zip`: AOI 06, Grading, first product, version 1
- `EMSR781_AOI07_GRA_PRODUCT_v1.zip`: AOI 07, Grading, first product, version 1
- `EMSR781_AOI08_GRA_PRODUCT_v1.zip`: AOI 08, Grading, first product, version 1
- `EMSR781_AOI09_GRA_PRODUCT_v1.zip`: AOI 09, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr781/emsr781-transportation/collection.json).
