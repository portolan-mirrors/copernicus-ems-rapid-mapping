# EMSR756 Flood in South West Poland: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR756](https://mapping.emergency.copernicus.eu/activations/EMSR756/), Flood in South West Poland (Flood, Poland, Czechia): 2,972 features from 10 product package(s), AOI 13 Klodzko, 14 Bystrzyca Klodzca, 15 Paczkow, 16 Nysa city, 17 Kamieniec Zabkowicki, 18 Ladek Zdroj, 19 Stronie Slaskie, 20 Glucholazy. Rows by `damage_gra`: Possibly damaged (1,953), Damaged (923), Destroyed (96). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR756. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR756] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr756-built-up.parquet` (GeoParquet), `emsr756-built-up.pmtiles` (tiles, layer `emsr756-built-up`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (2,972) |
| `product_type` | `GRA` (2,972) |
| `notation` | `Building point` (2,972) |
| `det_method` | `Photo-interpretation` (2,961), `Not Applicable` (11) |
| `damage_gra` | `Possibly damaged` (1,953), `Damaged` (923), `Destroyed` (96) |
| `obj_type` | `11-Residential Buildings` (1,545), `995-Unclassified` (1,097), `12-Non-residential Buildings` (330) |
| `info` | `997-Not Applicable` (2,640), `1271-Non-residential farm buildings` (69), `1241-Communication buildings, stations, terminals and associated buildings` (64), `1251-Industrial buildings` (53) |
| `dmg_src_name` | `GeoEye-1` (2,588), `WorldView-3` (384) |
| `or_src_name` | `Open Street Map` (2,309), `ESRI World Imagery` (473), `PlanetScope` (160), `WorldView-3` (30) |

## Provenance

From the EMS Rapid Mapping API record of EMSR756 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR756_AOI13_GRA_PRODUCT_v1.zip`: AOI 13, Grading, first product, version 1
- `EMSR756_AOI14_GRA_PRODUCT_v1.zip`: AOI 14, Grading, first product, version 1
- `EMSR756_AOI15_GRA_MONIT01_v1.zip`: AOI 15, Grading, monitoring 1, version 1
- `EMSR756_AOI15_GRA_PRODUCT_v1.zip`: AOI 15, Grading, first product, version 1
- `EMSR756_AOI16_GRA_PRODUCT_v1.zip`: AOI 16, Grading, first product, version 1
- `EMSR756_AOI17_GRA_PRODUCT_v1.zip`: AOI 17, Grading, first product, version 1
- `EMSR756_AOI18_GRA_PRODUCT_v1.zip`: AOI 18, Grading, first product, version 1
- `EMSR756_AOI19_GRA_MONIT01_v1.zip`: AOI 19, Grading, monitoring 1, version 1
- `EMSR756_AOI19_GRA_PRODUCT_v1.zip`: AOI 19, Grading, first product, version 1
- `EMSR756_AOI20_GRA_PRODUCT_v1.zip`: AOI 20, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr756/emsr756-built-up/collection.json).
