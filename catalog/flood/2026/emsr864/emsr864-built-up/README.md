# EMSR864 Flood in Portugal and Spain: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR864](https://mapping.emergency.copernicus.eu/activations/EMSR864/), Flood in Portugal and Spain (Flood, Portugal): 5,176 features from 7 product package(s), AOI 19 Marinha Grande North, 20 Marinha Grande South, 21 Leiria West, 22 Leiria East, 23 Cavalinhos, 24 Porto Do Carro, 25 Barreira. Rows by `damage_gra`: Damaged (3,069), Possibly damaged (1,842), Destroyed (265). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR864. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR864] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr864-built-up.parquet` (GeoParquet), `emsr864-built-up.pmtiles` (tiles, layer `emsr864-built-up`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (5,176) |
| `product_type` | `GRA` (5,176) |
| `notation` | `Building point` (5,176) |
| `det_method` | `Photo-interpretation` (5,176) |
| `damage_gra` | `Damaged` (3,069), `Possibly damaged` (1,842), `Destroyed` (265) |
| `obj_type` | `11-Residential Buildings` (4,212), `12-Non-residential Buildings` (964) |
| `info` | `997-Not Applicable` (4,212), `127-Other non-residential buildings` (792), `125-Industrial buildings and warehouses` (77), `1251-Industrial buildings` (64) |
| `dmg_src_name` | `Legion` (5,176) |
| `or_src_name` | `Open Street Map` (3,485), `ESRI World Imagery` (981), `Legion` (710) |

## Provenance

From the EMS Rapid Mapping API record of EMSR864 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR864_AOI19_GRA_PRODUCT_v1.zip`: AOI 19, Grading, first product, version 1
- `EMSR864_AOI20_GRA_PRODUCT_v1.zip`: AOI 20, Grading, first product, version 1
- `EMSR864_AOI21_GRA_PRODUCT_v1.zip`: AOI 21, Grading, first product, version 1
- `EMSR864_AOI22_GRA_PRODUCT_v1.zip`: AOI 22, Grading, first product, version 1
- `EMSR864_AOI23_GRA_PRODUCT_v1.zip`: AOI 23, Grading, first product, version 1
- `EMSR864_AOI24_GRA_PRODUCT_v1.zip`: AOI 24, Grading, first product, version 1
- `EMSR864_AOI25_GRA_PRODUCT_v1.zip`: AOI 25, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr864/emsr864-built-up/collection.json).
