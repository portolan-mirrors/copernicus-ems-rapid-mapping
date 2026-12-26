# EMSR659 Flood in Emilia-Romagna, Italy: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR659](https://mapping.emergency.copernicus.eu/activations/EMSR659/), Flood in Emilia-Romagna, Italy (Flood, Italy): 1,152 features from 6 product package(s), AOI 01 Spazzate-Sassatelli, 02 Lamone-Faenza, 03 Bagnacavallo, 04 Idice-Molinella, 05 Modigliana, 06 Fontanelice. Rows by `damage_gra`: Damaged (721), Possibly damaged (428), Destroyed (3). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR659. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR659] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr659-built-up.parquet` (GeoParquet), `emsr659-built-up.pmtiles` (tiles, layer `emsr659-built-up`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (1,152) |
| `product_type` | `GRA` (1,152) |
| `notation` | `Building point` (1,152) |
| `det_method` | `Photo-interpretation` (1,152) |
| `damage_gra` | `Damaged` (721), `Possibly damaged` (428), `Destroyed` (3) |
| `obj_type` | `995-Unclassified` (667), `11-Residential Buildings` (393), `12-Non-residential Buildings` (92) |
| `info` | `997-Not Applicable` (1,060), `1251-Industrial buildings` (88), `127-Other non-residential buildings` (2), `1272-Buildings used as places of worship and for religious activities` (2) |
| `dmg_src_name` | `Aerial Imagery` (1,125), `Pleiades-1A-1B` (27) |
| `or_src_name` | `Open Street Map` (1,075), `ESRI World Imagery` (76), `Pleiades-1A-1B` (1) |

## Provenance

From the EMS Rapid Mapping API record of EMSR659 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR659_AOI01_GRA_PRODUCT_v2.zip`: AOI 01, Grading, first product, version 2
- `EMSR659_AOI02_GRA_PRODUCT_v2.zip`: AOI 02, Grading, first product, version 2
- `EMSR659_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR659_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR659_AOI05_GRA_PRODUCT_v2.zip`: AOI 05, Grading, first product, version 2
- `EMSR659_AOI06_GRA_PRODUCT_v1.zip`: AOI 06, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr659/emsr659-built-up/collection.json).
