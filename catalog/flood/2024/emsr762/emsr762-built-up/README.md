# EMSR762 Flood in Emilia-Romagna, Italy: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR762](https://mapping.emergency.copernicus.eu/activations/EMSR762/), Flood in Emilia-Romagna, Italy (Flood, Italy): 591 features from 4 product package(s), AOI 04 Molinella, 06 Bagnacavallo, 07 Forli. Rows by `damage_gra`: Possibly damaged (488), Damaged (97), Destroyed (6). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR762. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR762] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr762-built-up.parquet` (GeoParquet), `emsr762-built-up.pmtiles` (tiles, layer `emsr762-built-up`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (591) |
| `product_type` | `GRA` (591) |
| `notation` | `Building point` (591) |
| `det_method` | `Photo-interpretation` (557), `Not Applicable` (34) |
| `damage_gra` | `Possibly damaged` (488), `Damaged` (97), `Destroyed` (6) |
| `obj_type` | `995-Unclassified` (296), `11-Residential Buildings` (213), `12-Non-residential Buildings` (82) |
| `info` | `997-Not Applicable` (535), `1251-Industrial buildings` (51), `127-Other non-residential buildings` (2), `1271-Non-residential farm buildings` (2) |
| `dmg_src_name` | `Drone Imagery` (529), `GeoEye-1` (62) |
| `or_src_name` | `Open Street Map` (557), `Drone Imagery` (25), `PlanetScope` (8), `GeoEye-1` (1) |

## Provenance

From the EMS Rapid Mapping API record of EMSR762 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR762_AOI04_GRA_MONIT01_v1.zip`: AOI 04, Grading, monitoring 1, version 1
- `EMSR762_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR762_AOI06_GRA_PRODUCT_v1.zip`: AOI 06, Grading, first product, version 1
- `EMSR762_AOI07_GRA_PRODUCT_v1.zip`: AOI 07, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr762/emsr762-built-up/collection.json).
