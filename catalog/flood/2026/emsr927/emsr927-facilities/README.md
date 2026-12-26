# EMSR927 Flood in Nepal: facilities

The facilities layers (`facilitiesA`, `facilitiesL`) of the Copernicus EMS Rapid Mapping activation [EMSR927](https://mapping.emergency.copernicus.eu/activations/EMSR927/), Flood in Nepal (Flood, Nepal): 31 features from 4 product package(s), AOI 01 Syapru Besi, 02 Timure, 03 Bidur. Rows by `damage_gra`: Destroyed (27), Possibly damaged (4). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR927. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR927] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr927-facilities.parquet` (GeoParquet), `emsr927-facilities.pmtiles` (tiles, layer `emsr927-facilities`), `styles/default.json`.

## Columns

33 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `facilitiesA` (23), `facilitiesL` (8) |
| `product_type` | `GRA` (31) |
| `notation` | `Not Applicable` (31) |
| `det_method` | `Photo-interpretation` (31) |
| `damage_gra` | `Destroyed` (27), `Possibly damaged` (4) |
| `obj_type` | `23-Complex Constructions on Industrial Sites` (20), `215-Harbours, waterways, dams and other waterworks` (7), `24-Other Civil Engineering Works` (2), `22-Pipelines, Communication and Electricity Lines` (2) |
| `info` | `23022-Power plant constructions Solar` (10), `2152-Dams` (7), `23020-Power plant constructions  Hydro-electric` (6), `23027-Power Substation` (2) |
| `dmg_src_name` | `ALOS` (14), `PERUSAT` (8), `RESURSP` (7), `Legion` (1) |
| `or_src_name` | `ESRI World Imagery` (23), `Open Street Map` (6), `Pleiades Neo` (2) |

## Provenance

From the EMS Rapid Mapping API record of EMSR927 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR927_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR927_AOI02_GRA_PRODUCT_v2.zip`: AOI 02, Grading, first product, version 2
- `EMSR927_AOI03_GRA_MONIT01_v1.zip`: AOI 03, Grading, monitoring 1, version 1
- `EMSR927_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr927/emsr927-facilities/collection.json).
