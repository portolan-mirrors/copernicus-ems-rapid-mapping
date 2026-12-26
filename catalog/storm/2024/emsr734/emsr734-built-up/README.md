# EMSR734 Tropical Cyclone BERYL-24, Caribbean and Central America.: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR734](https://mapping.emergency.copernicus.eu/activations/EMSR734/), Tropical Cyclone BERYL-24, Caribbean and Central America. (Storm, Mexico, Saint Vincent and the Grenadines, Grenada, Barbados, Jamaica): 6,957 features from 8 product package(s), AOI 02 Carriacou, 03 Petite Martinique, 04 Union Island, 06 Mayreau, 07 Canouan, 08 Mustique, 09 Bequia, 12 Salt Savannah. Rows by `damage_gra`: Destroyed (2,358), Damaged (2,358), Possibly damaged (2,241). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR734. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR734] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr734-built-up.parquet` (GeoParquet), `emsr734-built-up.pmtiles` (tiles, layer `emsr734-built-up`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (6,957) |
| `product_type` | `GRA` (6,957) |
| `notation` | `Building point` (6,957) |
| `det_method` | `Photo-interpretation` (6,692), `Not Applicable` (265) |
| `damage_gra` | `Destroyed` (2,358), `Damaged` (2,358), `Possibly damaged` (2,241) |
| `obj_type` | `11-Residential Buildings` (5,228), `995-Unclassified` (1,405), `12-Non-residential Buildings` (324) |
| `info` | `997-Not Applicable` (6,870), `1271-Non-residential farm buildings` (27), `121-Hotels and similar buildings` (23), `127-Other non-residential buildings` (10) |
| `dmg_src_name` | `Pleiades-1A-1B` (4,786), `WorldView-2` (2,112), `GeoEye-1` (59) |
| `or_src_name` | `Open Street Map` (4,618), `ESRI World Imagery` (1,240), `Pleiades-1A-1B` (807), `GeoEye-1` (278) |

## Provenance

From the EMS Rapid Mapping API record of EMSR734 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR734_AOI02_GRA_PRODUCT_v2.zip`: AOI 02, Grading, first product, version 2
- `EMSR734_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR734_AOI04_GRA_PRODUCT_v3.zip`: AOI 04, Grading, first product, version 3
- `EMSR734_AOI06_GRA_PRODUCT_v3.zip`: AOI 06, Grading, first product, version 3
- `EMSR734_AOI07_GRA_PRODUCT_v1.zip`: AOI 07, Grading, first product, version 1
- `EMSR734_AOI08_GRA_PRODUCT_v1.zip`: AOI 08, Grading, first product, version 1
- `EMSR734_AOI09_GRA_PRODUCT_v2.zip`: AOI 09, Grading, first product, version 2
- `EMSR734_AOI12_GRA_PRODUCT_v2.zip`: AOI 12, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr734/emsr734-built-up/collection.json).
