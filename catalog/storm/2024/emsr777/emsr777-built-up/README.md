# EMSR777 Tropical Storm Sara in Belize: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR777](https://mapping.emergency.copernicus.eu/activations/EMSR777/), Tropical Storm Sara in Belize (Storm, Belize): 59 features from 2 product package(s), AOI 03 Benque, 04 Maskall. Rows by `damage_gra`: Damaged (38), Possibly damaged (19), Destroyed (2). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR777. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR777] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr777-built-up.parquet` (GeoParquet), `emsr777-built-up.pmtiles` (tiles, layer `emsr777-built-up`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (59) |
| `product_type` | `GRA` (59) |
| `notation` | `Building point` (59) |
| `det_method` | `Photo-interpretation` (43), `Not Applicable` (16) |
| `damage_gra` | `Damaged` (38), `Possibly damaged` (19), `Destroyed` (2) |
| `obj_type` | `995-Unclassified` (39), `11-Residential Buildings` (14), `12-Non-residential Buildings` (6) |
| `info` | `997-Not Applicable` (53), `1263-School, university and research buildings` (5), `123-Wholesale and retail trade buildings` (1) |
| `dmg_src_name` | `WorldView-3` (59) |
| `or_src_name` | `Open Street Map` (45), `WorldView-3` (11), `Pleiades-1A-1B` (3) |

## Provenance

From the EMS Rapid Mapping API record of EMSR777 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR777_AOI03_GRA_PRODUCT_v2.zip`: AOI 03, Grading, first product, version 2
- `EMSR777_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr777/emsr777-built-up/collection.json).
