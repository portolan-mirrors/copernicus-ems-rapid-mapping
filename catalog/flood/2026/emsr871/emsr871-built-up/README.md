# EMSR871 Flood in Abruzzo, Molise and Basilicata regions, Italy: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR871](https://mapping.emergency.copernicus.eu/activations/EMSR871/), Flood in Abruzzo, Molise and Basilicata regions, Italy (Flood, Italy; event 2026-03-31, activated 2026-04-01): 27 features from 1 product package(s), AOI 01 Romualdi. Rows by `damage_gra`: Damaged (14), Possibly damaged (13). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR871. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR871] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr871-built-up.parquet` (GeoParquet), `emsr871-built-up.pmtiles` (tiles, layer `emsr871-built-up`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (27) |
| `product_type` | `GRA` (27) |
| `notation` | `Building point` (27) |
| `det_method` | `Photo-interpretation` (27) |
| `damage_gra` | `Damaged` (14), `Possibly damaged` (13) |
| `obj_type` | `12-Non-residential Buildings` (18), `11-Residential Buildings` (9) |
| `info` | `127-Other non-residential buildings` (18), `997-Not Applicable` (9) |
| `dmg_src_name` | `Legion` (27) |
| `or_src_name` | `ESRI World Imagery` (27) |

## Provenance

From the EMS Rapid Mapping API record of EMSR871 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr871/emsr871-built-up/collection.json).
