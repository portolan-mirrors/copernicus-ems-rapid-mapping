# EMSR894 Wildfire in Fontainebleau, France: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR894](https://mapping.emergency.copernicus.eu/activations/EMSR894/), Wildfire in Fontainebleau, France (Wildfire, France): 7,302 features from 2 product package(s), AOI 01 Fontainebleau. Rows by `damage_gra`: No visible damage (5,905), Possibly damaged (837), Not Analysed (560). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR894. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR894] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr894-transportation.parquet` (GeoParquet), `emsr894-transportation.pmtiles` (tiles, layer `emsr894-transportation`), `styles/default.json`.

## Columns

33 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (7,302) |
| `product_type` | `GRA` (7,302) |
| `notation` | `Not Applicable` (7,302) |
| `det_method` | `Automatic extraction` (6,239), `Not Applicable` (559), `Photo-interpretation` (504) |
| `damage_gra` | `No visible damage` (5,905), `Possibly damaged` (837), `Not Analysed` (560) |
| `obj_type` | `211-Highways, Streets and Roads` (7,302) |
| `info` | `21124-Cart Track` (3,544), `21122-Local Road` (2,086), `21123-No Driveway` (1,268), `21120-Primary Road` (206) |
| `dmg_src_name` | `Legion` (6,742), `Not Applicable` (560) |
| `or_src_name` | `Open Street Map` (7,302) |

## Provenance

From the EMS Rapid Mapping API record of EMSR894 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR894_AOI01_GRA_MONIT01_v1.zip`: AOI 01, Grading, monitoring 1, version 1
- `EMSR894_AOI01_GRA_PRODUCT_v2.zip`: AOI 01, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr894/emsr894-transportation/collection.json).
