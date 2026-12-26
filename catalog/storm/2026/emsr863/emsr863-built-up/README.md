# EMSR863 Tropical Cyclone FYTIA in  Madagascar: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR863](https://mapping.emergency.copernicus.eu/activations/EMSR863/), Tropical Cyclone FYTIA in  Madagascar (Storm, Madagascar; event 2026-01-30, activated 2026-02-02): 67 features from 1 product package(s), AOI 20 Ambato Boeny. Rows by `damage_gra`: Possibly damaged (58), Damaged (8), Destroyed (1). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR863. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR863] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr863-built-up.parquet` (GeoParquet), `emsr863-built-up.pmtiles` (tiles, layer `emsr863-built-up`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (67) |
| `product_type` | `GRA` (67) |
| `notation` | `Building point` (67) |
| `det_method` | `Photo-interpretation` (67) |
| `damage_gra` | `Possibly damaged` (58), `Damaged` (8), `Destroyed` (1) |
| `obj_type` | `11-Residential Buildings` (66), `12-Non-residential Buildings` (1) |
| `info` | `997-Not Applicable` (66), `127-Other non-residential buildings` (1) |
| `dmg_src_name` | `Legion` (67) |
| `or_src_name` | `ESRI World Imagery` (60), `Open Street Map` (6), `Legion` (1) |

## Provenance

From the EMS Rapid Mapping API record of EMSR863 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2026/emsr863/emsr863-built-up/collection.json).
