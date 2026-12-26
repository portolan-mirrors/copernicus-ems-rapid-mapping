# EMSR859 Wildfires in the Biobio and Nuble Regions, Chile: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR859](https://mapping.emergency.copernicus.eu/activations/EMSR859/), Wildfires in the Biobio and Nuble Regions, Chile (Wildfire, Chile): 7,676 features from 4 product package(s), AOI 01 San Rosendo, 02 Chiguaihue, 03 Santa Barbara, 04 Conception. Rows by `damage_gra`: Possibly damaged (7,676). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR859. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR859] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr859-built-up.parquet` (GeoParquet), `emsr859-built-up.pmtiles` (tiles, layer `emsr859-built-up`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (7,676) |
| `product_type` | `GRA` (7,676) |
| `notation` | `Building point` (7,676) |
| `det_method` | `Photo-interpretation` (7,676) |
| `damage_gra` | `Possibly damaged` (7,676) |
| `obj_type` | `11-Residential Buildings` (7,671), `12-Non-residential Buildings` (5) |
| `info` | `997-Not Applicable` (7,671), `127-Other non-residential buildings` (5) |
| `dmg_src_name` | `SPOT-6-7` (6,787), `Pleiades-1A-1B` (806), `PlanetScope` (83) |
| `or_src_name` | `Open Street Map` (7,571), `Sentinel-2` (83), `ESRI World Imagery` (22) |

## Provenance

From the EMS Rapid Mapping API record of EMSR859 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR859_AOI01_GRA_PRODUCT_v3.zip`: AOI 01, Grading, first product, version 3
- `EMSR859_AOI02_GRA_PRODUCT_v3.zip`: AOI 02, Grading, first product, version 3
- `EMSR859_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR859_AOI04_GRA_PRODUCT_v2.zip`: AOI 04, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr859/emsr859-built-up/collection.json).
