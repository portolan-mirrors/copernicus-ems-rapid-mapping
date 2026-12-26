# EMSR764 Flood in Lower Austria, Austria: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR764](https://mapping.emergency.copernicus.eu/activations/EMSR764/), Flood in Lower Austria, Austria (Flood, Austria): 125 features from 3 product package(s), AOI 01 Mank, 02 Lilienfeld, 03 Gaming. Rows by `damage_gra`: Possibly damaged (117), Damaged (6), Destroyed (2). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR764. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR764] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr764-built-up.parquet` (GeoParquet), `emsr764-built-up.pmtiles` (tiles, layer `emsr764-built-up`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (125) |
| `product_type` | `GRA` (125) |
| `notation` | `Building point` (125) |
| `det_method` | `Photo-interpretation` (125) |
| `damage_gra` | `Possibly damaged` (117), `Damaged` (6), `Destroyed` (2) |
| `obj_type` | `995-Unclassified` (85), `11-Residential Buildings` (33), `12-Non-residential Buildings` (7) |
| `info` | `997-Not Applicable` (121), `1274-Other buildings not elsewhere classified` (2), `123-Wholesale and retail trade buildings` (1), `1272-Buildings used as places of worship and for religious activities` (1) |
| `dmg_src_name` | `WorldView-3` (125) |
| `or_src_name` | `Open Street Map` (89), `PlanetScope` (30), `WorldView-3` (6) |

## Provenance

From the EMS Rapid Mapping API record of EMSR764 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR764_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR764_AOI02_GRA_PRODUCT_v2.zip`: AOI 02, Grading, first product, version 2
- `EMSR764_AOI03_GRA_PRODUCT_v2.zip`: AOI 03, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr764/emsr764-built-up/collection.json).
