# EMSR656 Fire in Castellon and Teruel provinces, Spain: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR656](https://mapping.emergency.copernicus.eu/activations/EMSR656/), Fire in Castellon and Teruel provinces, Spain (Wildfire, Spain; event 2023-03-23, activated 2023-03-24): 188 features from 1 product package(s), AOI 01 Villanueva de Viver. Rows by `damage_gra`: Possibly damaged (184), Damaged (2), Destroyed (2). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR656. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR656] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr656-built-up.parquet` (GeoParquet), `emsr656-built-up.pmtiles` (tiles, layer `emsr656-built-up`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (188) |
| `product_type` | `GRA` (188) |
| `notation` | `Building point` (188) |
| `det_method` | `Photo-interpretation` (188) |
| `damage_gra` | `Possibly damaged` (184), `Damaged` (2), `Destroyed` (2) |
| `obj_type` | `11-Residential Buildings` (171), `995-Unclassified` (17) |
| `info` | `997-Not Applicable` (188) |
| `dmg_src_name` | `GeoEye-1` (188) |
| `or_src_name` | `GeoEye-1` (175), `Open Street Map` (13) |

## Provenance

From the EMS Rapid Mapping API record of EMSR656 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr656/emsr656-built-up/collection.json).
