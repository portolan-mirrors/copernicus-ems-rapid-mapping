# EMSR703 Tropical cyclone OTIS-23 in Acapulco, Mexico: built-up areas and damage

The built-up areas and damage layers (`builtUpA`) of the Copernicus EMS Rapid Mapping activation [EMSR703](https://mapping.emergency.copernicus.eu/activations/EMSR703/), Tropical cyclone OTIS-23 in Acapulco, Mexico (Storm, Mexico): 15,720 features from 4 product package(s), AOI 01 Acapulco Coast, 02 Acapulco Inland. Rows by `damage_gra`: Damaged (12,276), Destroyed (2,509), Possibly damaged (935). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR703. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR703] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr703-built-up.parquet` (GeoParquet), `emsr703-built-up.pmtiles` (tiles, layer `emsr703-built-up`), `styles/default.json`.

## Columns

32 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `real`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpA` (15,720) |
| `product_type` | `GRA` (15,720) |
| `notation` | `Building block` (15,720) |
| `det_method` | `Photo-interpretation` (15,720) |
| `damage_gra` | `Damaged` (12,276), `Destroyed` (2,509), `Possibly damaged` (935) |
| `obj_type` | `11-Residential Buildings` (15,262), `12-Non-residential Buildings` (458) |
| `info` | `997-Not Applicable` (15,264), `127-Other non-residential buildings` (410), `126-Public entertainment, education, hospital or institutional care buildings` (18), `125-Industrial buildings and warehouses` (12) |
| `dmg_src_name` | `Pleiades Neo` (11,350), `<null>` (4,111), `WorldView-3` (259) |
| `or_src_name` | `ESRI World Imagery` (15,478), `Open Street Map` (121), `<null>` (121) |

## Provenance

From the EMS Rapid Mapping API record of EMSR703 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR703_AOI01_GRA_MONIT01_v2.zip`: AOI 01, Grading, monitoring 1, version 2
- `EMSR703_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR703_AOI02_GRA_MONIT01_v2.zip`: AOI 02, Grading, monitoring 1, version 2
- `EMSR703_AOI02_GRA_PRODUCT_v2.zip`: AOI 02, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2023/emsr703/emsr703-built-up/collection.json).
