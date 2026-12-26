# EMSR838 Flood in Pakistan: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR838](https://mapping.emergency.copernicus.eu/activations/EMSR838/), Flood in Pakistan (Flood, Pakistan): 2,699 features from 2 product package(s), AOI 10 Daggar, 11 Wakeel Abad. Rows by `damage_gra`: Possibly damaged (2,658), Damaged (28), Destroyed (13). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR838. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR838] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr838-built-up.parquet` (GeoParquet), `emsr838-built-up.pmtiles` (tiles, layer `emsr838-built-up`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (2,699) |
| `product_type` | `GRA` (2,699) |
| `notation` | `Building point` (2,699) |
| `det_method` | `Photo-interpretation` (2,635), `Not Applicable` (64) |
| `damage_gra` | `Possibly damaged` (2,658), `Damaged` (28), `Destroyed` (13) |
| `obj_type` | `11-Residential Buildings` (2,620), `12-Non-residential Buildings` (79) |
| `info` | `997-Not Applicable` (2,620), `127-Other non-residential buildings` (68), `1274-Other buildings not elsewhere classified` (10), `1272-Buildings used as places of worship and for religious activities` (1) |
| `dmg_src_name` | `Pleiades Neo` (2,699) |
| `or_src_name` | `Pleiades Neo` (2,094), `ESRI World Imagery` (605) |

## Provenance

From the EMS Rapid Mapping API record of EMSR838 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR838_AOI10_GRA_PRODUCT_v1.zip`: AOI 10, Grading, first product, version 1
- `EMSR838_AOI11_GRA_PRODUCT_v1.zip`: AOI 11, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr838/emsr838-built-up/collection.json).
