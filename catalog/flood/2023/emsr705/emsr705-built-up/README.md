# EMSR705 Flood in Tuscany region, Italy: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR705](https://mapping.emergency.copernicus.eu/activations/EMSR705/), Flood in Tuscany region, Italy (Flood, Italy): 854 features from 2 product package(s), AOI 04 Quarrata, 06 Montemurlo. Rows by `damage_gra`: Possibly damaged (732), Damaged (122). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR705. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR705] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr705-built-up.parquet` (GeoParquet), `emsr705-built-up.pmtiles` (tiles, layer `emsr705-built-up`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (854) |
| `product_type` | `GRA` (854) |
| `notation` | `Building point` (854) |
| `det_method` | `Photo-interpretation` (854) |
| `damage_gra` | `Possibly damaged` (732), `Damaged` (122) |
| `obj_type` | `995-Unclassified` (617), `12-Non-residential Buildings` (214), `11-Residential Buildings` (23) |
| `info` | `997-Not Applicable` (640), `127-Other non-residential buildings` (131), `1251-Industrial buildings` (77), `1272-Buildings used as places of worship and for religious activities` (4) |
| `dmg_src_name` | `Pleiades-1A-1B` (854) |
| `or_src_name` | `Open Street Map` (724), `ESRI World Imagery` (130) |

## Provenance

From the EMS Rapid Mapping API record of EMSR705 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR705_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR705_AOI06_GRA_PRODUCT_v2.zip`: AOI 06, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr705/emsr705-built-up/collection.json).
