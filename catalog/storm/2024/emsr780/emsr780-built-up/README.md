# EMSR780 Tropical Cyclone CHIDO in Mayotte, France: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR780](https://mapping.emergency.copernicus.eu/activations/EMSR780/), Tropical Cyclone CHIDO in Mayotte, France (Storm, France): 25,400 features from 7 product package(s), AOI 02 Koungou, 03 Kaweni, 04 Mamoudzou, 05 La Vigie, 06 Majicavo-Koropa, 07 Bandrele, 08 Dembeni. Rows by `damage_gra`: Destroyed (10,878), Damaged (9,144), Possibly damaged (5,378). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR780. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR780] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr780-built-up.parquet` (GeoParquet), `emsr780-built-up.pmtiles` (tiles, layer `emsr780-built-up`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (25,400) |
| `product_type` | `GRA` (25,400) |
| `notation` | `Building point` (25,400) |
| `det_method` | `Photo-interpretation` (25,374), `Not Applicable` (26) |
| `damage_gra` | `Destroyed` (10,878), `Damaged` (9,144), `Possibly damaged` (5,378) |
| `obj_type` | `995-Unclassified` (17,438), `11-Residential Buildings` (7,322), `12-Non-residential Buildings` (640) |
| `info` | `997-Not Applicable` (24,760), `127-Other non-residential buildings` (269), `123-Wholesale and retail trade buildings` (99), `1263-School, university and research buildings` (82) |
| `dmg_src_name` | `Pleiades-1A-1B` (19,102), `Pleiades Neo` (6,298) |
| `or_src_name` | `Open Street Map` (23,732), `Pleiades-1A-1B` (1,027), `Pleiades Neo` (267), `ESRI World Imagery` (213) |

## Provenance

From the EMS Rapid Mapping API record of EMSR780 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR780_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR780_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR780_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR780_AOI05_GRA_PRODUCT_v1.zip`: AOI 05, Grading, first product, version 1
- `EMSR780_AOI06_GRA_PRODUCT_v1.zip`: AOI 06, Grading, first product, version 1
- `EMSR780_AOI07_GRA_PRODUCT_v1.zip`: AOI 07, Grading, first product, version 1
- `EMSR780_AOI08_GRA_PRODUCT_v1.zip`: AOI 08, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr780/emsr780-built-up/collection.json).
