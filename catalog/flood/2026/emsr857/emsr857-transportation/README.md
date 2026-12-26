# EMSR857 Flood in  Mozambique and South Africa: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR857](https://mapping.emergency.copernicus.eu/activations/EMSR857/), Flood in  Mozambique and South Africa (Flood, Mozambique, South Africa): 4,530 features from 6 product package(s), AOI 11 Barragem de Macarretane, 12 Massingir Dam, 13 Pequenos Libombos Dam, 14 Corumana Dam, 17 Senteeko Dam. Rows by `damage_gra`: Not Analysed (2,235), No visible damage (2,208), Damaged (52), and 1 more values (35 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR857. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR857] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr857-transportation.parquet` (GeoParquet), `emsr857-transportation.pmtiles` (tiles, layer `emsr857-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (4,530) |
| `product_type` | `GRA` (4,530) |
| `notation` | `Not Applicable` (4,530) |
| `det_method` | `Photo-interpretation` (4,269), `Not Applicable` (261) |
| `damage_gra` | `Not Analysed` (2,235), `No visible damage` (2,208), `Damaged` (52), `Possibly damaged` (35) |
| `obj_type` | `211-Highways, Streets and Roads` (4,511), `212-Railways` (10), `213-Airfield` (9) |
| `info` | `21124-Cart Track` (4,143), `21122-Local Road` (343), `21121-Secondary Road` (25), `2121-Long-distance railways` (10) |
| `dmg_src_name` | `Legion` (4,097), `Not Applicable` (257), `WorldView-3` (66), `GeoEye-1` (57) |
| `or_src_name` | `Open Street Map` (4,481), `ESRI World Imagery` (49) |

## Provenance

From the EMS Rapid Mapping API record of EMSR857 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR857_AOI11_GRA_MONIT01_v1.zip`: AOI 11, Grading, monitoring 1, version 1
- `EMSR857_AOI11_GRA_PRODUCT_v1.zip`: AOI 11, Grading, first product, version 1
- `EMSR857_AOI12_GRA_PRODUCT_v1.zip`: AOI 12, Grading, first product, version 1
- `EMSR857_AOI13_GRA_MONIT01_v1.zip`: AOI 13, Grading, monitoring 1, version 1
- `EMSR857_AOI14_GRA_PRODUCT_v1.zip`: AOI 14, Grading, first product, version 1
- `EMSR857_AOI17_GRA_PRODUCT_v1.zip`: AOI 17, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr857/emsr857-transportation/collection.json).
