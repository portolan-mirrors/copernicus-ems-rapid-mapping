# EMSR808 Storm in Gironde Coast, France: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR808](https://mapping.emergency.copernicus.eu/activations/EMSR808/), Storm in Gironde Coast, France (Storm, France; event 2025-06-24, activated 2025-06-27): 3 features from 1 product package(s), AOI 07 Gujan Mestras. Rows by `damage_gra`: Destroyed (2), Damaged (1). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR808. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR808] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr808-built-up.parquet` (GeoParquet), `emsr808-built-up.pmtiles` (tiles, layer `emsr808-built-up`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (3) |
| `product_type` | `GRA` (3) |
| `notation` | `Building point` (3) |
| `det_method` | `Photo-interpretation` (3) |
| `damage_gra` | `Destroyed` (2), `Damaged` (1) |
| `obj_type` | `11-Residential Buildings` (3) |
| `info` | `997-Not Applicable` (3) |
| `dmg_src_name` | `Pleiades Neo` (3) |
| `or_src_name` | `Open Street Map` (3) |

## Provenance

From the EMS Rapid Mapping API record of EMSR808 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2025/emsr808/emsr808-built-up/collection.json).
