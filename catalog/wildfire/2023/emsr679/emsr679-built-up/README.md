# EMSR679 Wildfire in Thessaly region, Greece: built-up areas and damage

The built-up areas and damage layers (`builtUpA`) of the Copernicus EMS Rapid Mapping activation [EMSR679](https://mapping.emergency.copernicus.eu/activations/EMSR679/), Wildfire in Thessaly region, Greece (Wildfire, Greece; event 2023-07-26, activated 2023-07-27): 299 features from 1 product package(s), AOI 01 Agios Georgios Feron. Rows by `damage_gra`: Possibly damaged (278), Damaged (18), Destroyed (3). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR679. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR679] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr679-built-up.parquet` (GeoParquet), `emsr679-built-up.pmtiles` (tiles, layer `emsr679-built-up`), `styles/default.json`.

## Columns

32 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `real`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpA` (299) |
| `product_type` | `GRA` (299) |
| `notation` | `Building block` (299) |
| `det_method` | `Photo-interpretation` (299) |
| `damage_gra` | `Possibly damaged` (278), `Damaged` (18), `Destroyed` (3) |
| `obj_type` | `12-Non-residential Buildings` (220), `11-Residential Buildings` (79) |
| `info` | `1271-Non-residential farm buildings` (164), `997-Not Applicable` (79), `1251-Industrial buildings` (44), `1279-Military` (12) |
| `dmg_src_name` | `GeoEye-1` (299) |
| `or_src_name` | `ESRI World Imagery` (239), `Open Street Map` (60) |

## Provenance

From the EMS Rapid Mapping API record of EMSR679 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr679/emsr679-built-up/collection.json).
