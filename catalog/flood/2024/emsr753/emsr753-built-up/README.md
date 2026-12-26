# EMSR753 Flood in Borno, Nigeria: built-up areas and damage

The built-up areas and damage layers (`builtUpA`) of the Copernicus EMS Rapid Mapping activation [EMSR753](https://mapping.emergency.copernicus.eu/activations/EMSR753/), Flood in Borno, Nigeria (Flood, Nigeria): 2,417 features from 2 product package(s), AOI 01 Maiduguri. Rows by `damage_gra`: Possibly damaged (2,411), Damaged (6). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR753. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR753] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr753-built-up.parquet` (GeoParquet), `emsr753-built-up.pmtiles` (tiles, layer `emsr753-built-up`), `styles/default.json`.

## Columns

32 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `real`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpA` (2,417) |
| `product_type` | `GRA` (2,417) |
| `notation` | `Building block` (2,417) |
| `det_method` | `Photo-interpretation` (2,417) |
| `damage_gra` | `Possibly damaged` (2,411), `Damaged` (6) |
| `obj_type` | `11-Residential Buildings` (2,402), `12-Non-residential Buildings` (15) |
| `info` | `997-Not Applicable` (2,402), `123-Wholesale and retail trade buildings` (6), `1264-Hospital or institutional care buildings` (6), `1263-School, university and research buildings` (3) |
| `dmg_src_name` | `GeoEye-1` (1,230), `Pleiades-1A-1B` (1,187) |
| `or_src_name` | `Open Street Map` (2,357), `Pleiades-1A-1B` (60) |

## Provenance

From the EMS Rapid Mapping API record of EMSR753 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR753_AOI01_GRA_MONIT01_v1.zip`: AOI 01, Grading, monitoring 1, version 1
- `EMSR753_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr753/emsr753-built-up/collection.json).
