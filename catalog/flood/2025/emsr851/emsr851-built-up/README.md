# EMSR851 Flood in  Sri Lanka: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR851](https://mapping.emergency.copernicus.eu/activations/EMSR851/), Flood in  Sri Lanka (Flood, Sri Lanka; event 2025-11-30, activated 2025-12-01): 21,068 features from 16 product package(s), AOI 01 Colombo, 04 Hakgala, 05 Pulmoddai, 06 Angoda, 07 Malwana, 08 Pugoda, 09 Gampola, 10 Pottuvil, 11 Nainakadu, 15 Moragahakanda, 17 Saliyawewa, 19 Chemmalai, 20 Kaluwa Vaadi. Rows by `damage_gra`: Possibly damaged (20,408), Damaged (418), Destroyed (242). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR851. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR851] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr851-built-up.parquet` (GeoParquet), `emsr851-built-up.pmtiles` (tiles, layer `emsr851-built-up`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (21,068) |
| `product_type` | `GRA` (21,068) |
| `notation` | `Building point` (21,068) |
| `det_method` | `Photo-interpretation` (17,385), `Not Applicable` (3,683) |
| `damage_gra` | `Possibly damaged` (20,408), `Damaged` (418), `Destroyed` (242) |
| `obj_type` | `11-Residential Buildings` (20,861), `995-Unclassified` (138), `12-Non-residential Buildings` (69) |
| `info` | `997-Not Applicable` (20,999), `1251-Industrial buildings` (37), `123-Wholesale and retail trade buildings` (9), `1263-School, university and research buildings` (6) |
| `dmg_src_name` | `Pleiades Neo` (11,721), `WorldView-3` (4,608), `Pleiades-1A-1B` (2,883), `GeoEye` (1,179) |
| `or_src_name` | `Open Street Map` (19,226), `ESRI World Imagery` (1,272), `Pleiades Neo` (506), `WorldView-2` (51) |

## Provenance

From the EMS Rapid Mapping API record of EMSR851 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr851/emsr851-built-up/collection.json).
