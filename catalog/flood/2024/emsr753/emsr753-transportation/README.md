# EMSR753 Flood in Borno, Nigeria: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR753](https://mapping.emergency.copernicus.eu/activations/EMSR753/), Flood in Borno, Nigeria (Flood, Nigeria): 3,505 features from 2 product package(s), AOI 01 Maiduguri. Rows by `damage_gra`: Possibly damaged (3,499), Destroyed (6). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR753. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR753] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr753-transportation.parquet` (GeoParquet), `emsr753-transportation.pmtiles` (tiles, layer `emsr753-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (3,505) |
| `product_type` | `GRA` (3,505) |
| `notation` | `Not Applicable` (3,505) |
| `det_method` | `Photo-interpretation` (3,476), `Not Applicable` (29) |
| `damage_gra` | `Possibly damaged` (3,499), `Destroyed` (6) |
| `obj_type` | `211-Highways, Streets and Roads` (3,485), `212-Railways` (20) |
| `info` | `21122-Local Road` (2,613), `21124-Cart Track` (623), `21121-Secondary Road` (109), `21123-No Driveway` (50) |
| `dmg_src_name` | `Pleiades-1A-1B` (1,756), `GeoEye-1` (1,749) |
| `or_src_name` | `Open Street Map` (3,505) |

## Provenance

From the EMS Rapid Mapping API record of EMSR753 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR753_AOI01_GRA_MONIT01_v1.zip`: AOI 01, Grading, monitoring 1, version 1
- `EMSR753_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr753/emsr753-transportation/collection.json).
