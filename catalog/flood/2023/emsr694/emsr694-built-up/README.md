# EMSR694 Flood in Spain: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR694](https://mapping.emergency.copernicus.eu/activations/EMSR694/), Flood in Spain (Flood, Spain): 158 features from 2 product package(s), AOI 02 Calalberche, 03 El Alamo. Rows by `damage_gra`: Possibly damaged (130), Damaged (25), Destroyed (3). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR694. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR694] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr694-built-up.parquet` (GeoParquet), `emsr694-built-up.pmtiles` (tiles, layer `emsr694-built-up`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (158) |
| `product_type` | `GRA` (158) |
| `notation` | `Building point` (158) |
| `det_method` | `Photo-interpretation` (158) |
| `damage_gra` | `Possibly damaged` (130), `Damaged` (25), `Destroyed` (3) |
| `obj_type` | `11-Residential Buildings` (98), `12-Non-residential Buildings` (57), `995-Unclassified` (3) |
| `info` | `997-Not Applicable` (138), `1271-Non-residential farm buildings` (16), `1278-Shelter` (4) |
| `dmg_src_name` | `Pleiades-1A-1B` (158) |
| `or_src_name` | `Pleiades-1A-1B` (147), `ESRI World Imagery` (6), `Open Street Map` (5) |

## Provenance

From the EMS Rapid Mapping API record of EMSR694 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR694_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR694_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr694/emsr694-built-up/collection.json).
