# EMSR871 Flood in Abruzzo, Molise and Basilicata regions, Italy: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR871](https://mapping.emergency.copernicus.eu/activations/EMSR871/), Flood in Abruzzo, Molise and Basilicata regions, Italy (Flood, Italy): 1,129 features from 2 product package(s), AOI 01 Romualdi, 04 Pisticci. Rows by `damage_gra`: No visible damage (1,104), Possibly damaged (23), Damaged (2). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR871. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR871] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr871-transportation.parquet` (GeoParquet), `emsr871-transportation.pmtiles` (tiles, layer `emsr871-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (1,129) |
| `product_type` | `GRA` (1,129) |
| `notation` | `Not Applicable` (1,129) |
| `det_method` | `Photo-interpretation` (1,129) |
| `damage_gra` | `No visible damage` (1,104), `Possibly damaged` (23), `Damaged` (2) |
| `obj_type` | `211-Highways, Streets and Roads` (1,096), `212-Railways` (32), `213-Airfield` (1) |
| `info` | `21122-Local Road` (688), `21124-Cart Track` (180), `2111-Highways` (159), `21121-Secondary Road` (36) |
| `dmg_src_name` | `Not Applicable` (887), `WorldView-3` (239), `Legion` (3) |
| `or_src_name` | `Open Street Map` (1,126), `ESRI World Imagery` (3) |

## Provenance

From the EMS Rapid Mapping API record of EMSR871 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR871_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR871_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr871/emsr871-transportation/collection.json).
