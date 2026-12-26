# EMSR770 Flood in Bosnia and Herzegovina: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR770](https://mapping.emergency.copernicus.eu/activations/EMSR770/), Flood in Bosnia and Herzegovina (Flood, Bosnia and Herzegovina): 265 features from 5 product package(s), AOI 01 Konjic, 02 Jablanica, 03 Bakovici. Rows by `damage_gra`: Possibly damaged (116), Destroyed (95), Damaged (54). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR770. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR770] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr770-transportation.parquet` (GeoParquet), `emsr770-transportation.pmtiles` (tiles, layer `emsr770-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (265) |
| `product_type` | `GRA` (265) |
| `notation` | `Not Applicable` (265) |
| `det_method` | `Photo-interpretation` (265) |
| `damage_gra` | `Possibly damaged` (116), `Destroyed` (95), `Damaged` (54) |
| `obj_type` | `211-Highways, Streets and Roads` (253), `212-Railways` (12) |
| `info` | `21122-Local Road` (83), `21124-Cart Track` (79), `21120-Primary Road` (79), `2121-Long-distance railways` (12) |
| `dmg_src_name` | `Pleiades-1A-1B` (230), `SPOT-6-7` (35) |
| `or_src_name` | `Open Street Map` (265) |

## Provenance

From the EMS Rapid Mapping API record of EMSR770 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR770_AOI01_GRA_PRODUCT_v2.zip`: AOI 01, Grading, first product, version 2
- `EMSR770_AOI02_GRA_MONIT01_v1.zip`: AOI 02, Grading, monitoring 1, version 1
- `EMSR770_AOI02_GRA_MONIT02_v2.zip`: AOI 02, Grading, monitoring 2, version 2
- `EMSR770_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR770_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr770/emsr770-transportation/collection.json).
