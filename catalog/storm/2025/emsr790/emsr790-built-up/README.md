# EMSR790 Storm in La Reunion, France: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR790](https://mapping.emergency.copernicus.eu/activations/EMSR790/), Storm in La Reunion, France (Storm, France): 1,377 features from 2 product package(s), AOI 02 Saint Denis, 03 Saint Benoit. Rows by `damage_gra`: Possibly damaged (1,196), Damaged (165), Destroyed (16). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR790. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR790] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr790-built-up.parquet` (GeoParquet), `emsr790-built-up.pmtiles` (tiles, layer `emsr790-built-up`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (1,377) |
| `product_type` | `GRA` (1,377) |
| `notation` | `Building point` (1,377) |
| `det_method` | `Photo-interpretation` (1,376), `Not Applicable` (1) |
| `damage_gra` | `Possibly damaged` (1,196), `Damaged` (165), `Destroyed` (16) |
| `obj_type` | `995-Unclassified` (907), `11-Residential Buildings` (354), `12-Non-residential Buildings` (116) |
| `info` | `997-Not Applicable` (1,261), `127-Other non-residential buildings` (98), `1241-Communication buildings, stations, terminals and associated buildings` (11), `123-Wholesale and retail trade buildings` (7) |
| `dmg_src_name` | `WorldView-3` (1,377) |
| `or_src_name` | `Open Street Map` (1,145), `WorldView-3` (232) |

## Provenance

From the EMS Rapid Mapping API record of EMSR790 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR790_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR790_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2025/emsr790/emsr790-built-up/collection.json).
