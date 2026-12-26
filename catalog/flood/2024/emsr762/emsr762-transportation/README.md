# EMSR762 Flood in Emilia-Romagna, Italy: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR762](https://mapping.emergency.copernicus.eu/activations/EMSR762/), Flood in Emilia-Romagna, Italy (Flood, Italy): 139 features from 4 product package(s), AOI 04 Molinella, 06 Bagnacavallo, 07 Forli. Rows by `damage_gra`: Destroyed (67), Possibly damaged (51), Damaged (21). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR762. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR762] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr762-transportation.parquet` (GeoParquet), `emsr762-transportation.pmtiles` (tiles, layer `emsr762-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (139) |
| `product_type` | `GRA` (139) |
| `notation` | `Not Applicable` (139) |
| `det_method` | `Photo-interpretation` (113), `Not Applicable` (26) |
| `damage_gra` | `Destroyed` (67), `Possibly damaged` (51), `Damaged` (21) |
| `obj_type` | `211-Highways, Streets and Roads` (139) |
| `info` | `21124-Cart Track` (101), `21122-Local Road` (26), `21123-No Driveway` (12) |
| `dmg_src_name` | `Drone Imagery` (91), `GeoEye-1` (48) |
| `or_src_name` | `Open Street Map` (139) |

## Provenance

From the EMS Rapid Mapping API record of EMSR762 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR762_AOI04_GRA_MONIT01_v1.zip`: AOI 04, Grading, monitoring 1, version 1
- `EMSR762_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR762_AOI06_GRA_PRODUCT_v1.zip`: AOI 06, Grading, first product, version 1
- `EMSR762_AOI07_GRA_PRODUCT_v1.zip`: AOI 07, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr762/emsr762-transportation/collection.json).
