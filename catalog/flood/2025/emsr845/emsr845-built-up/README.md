# EMSR845 Flood in Mexico: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR845](https://mapping.emergency.copernicus.eu/activations/EMSR845/), Flood in Mexico (Flood, Mexico): 2,114 features from 3 product package(s), AOI 02 Cazones de Herrera, 03 Poza Rica, 05 Nuevo Necaxa. Rows by `damage_gra`: Possibly damaged (1,947), Damaged (145), Destroyed (22). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR845. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR845] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr845-built-up.parquet` (GeoParquet), `emsr845-built-up.pmtiles` (tiles, layer `emsr845-built-up`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (2,114) |
| `product_type` | `GRA` (2,114) |
| `notation` | `Building point` (2,114) |
| `det_method` | `Photo-interpretation` (2,114) |
| `damage_gra` | `Possibly damaged` (1,947), `Damaged` (145), `Destroyed` (22) |
| `obj_type` | `11-Residential Buildings` (2,069), `12-Non-residential Buildings` (45) |
| `info` | `997-Not Applicable` (2,069), `127-Other non-residential buildings` (36), `1251-Industrial buildings` (9) |
| `dmg_src_name` | `GeoEye-1` (2,028), `Legion` (86) |
| `or_src_name` | `Other` (2,114) |

## Provenance

From the EMS Rapid Mapping API record of EMSR845 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR845_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR845_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR845_AOI05_GRA_PRODUCT_v1.zip`: AOI 05, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr845/emsr845-built-up/collection.json).
