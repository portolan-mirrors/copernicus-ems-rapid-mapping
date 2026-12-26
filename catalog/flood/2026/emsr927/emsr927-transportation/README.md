# EMSR927 Flood in Nepal: transportation

The transportation layers (`transportationL`, `transportationP`, `transportationA`) of the Copernicus EMS Rapid Mapping activation [EMSR927](https://mapping.emergency.copernicus.eu/activations/EMSR927/), Flood in Nepal (Flood, Nepal): 2,495 features from 6 product package(s), AOI 01 Syapru Besi, 02 Timure, 03 Bidur, 05 Phosretar. Rows by `damage_gra`: No visible damage (1,217), Destroyed (819), Possibly damaged (267), and 2 more values (192 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR927. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR927] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr927-transportation.parquet` (GeoParquet), `emsr927-transportation.pmtiles` (tiles, layer `emsr927-transportation`), `styles/default.json`.

## Columns

33 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (2,415), `transportationP` (74), `transportationA` (6) |
| `product_type` | `GRA` (2,495) |
| `notation` | `Not Applicable` (2,495) |
| `det_method` | `Photo-interpretation` (2,495) |
| `damage_gra` | `No visible damage` (1,217), `Destroyed` (819), `Possibly damaged` (267), `Not Analysed` (151) |
| `obj_type` | `211-Highways, Streets and Roads` (2,361), `214-Bridges, Elevated Highways, Tunnels and Subways` (128), `213-Airfield` (6) |
| `info` | `21124-Cart Track` (1,667), `21122-Local Road` (317), `21120-Primary Road` (284), `2141-Bridges and elevated highways` (128) |
| `dmg_src_name` | `ALOS` (635), `RESURSP` (579), `Legion` (464), `Pleiades Neo` (350) |
| `or_src_name` | `Open Street Map` (2,327), `ESRI World Imagery` (99), `Pleiades Neo` (61), `Pleiades-1A-1B` (8) |

## Provenance

From the EMS Rapid Mapping API record of EMSR927 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR927_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR927_AOI02_GRA_PRODUCT_v2.zip`: AOI 02, Grading, first product, version 2
- `EMSR927_AOI03_GRA_MONIT01_v1.zip`: AOI 03, Grading, monitoring 1, version 1
- `EMSR927_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR927_AOI05_GRA_MONIT01_v2.zip`: AOI 05, Grading, monitoring 1, version 2
- `EMSR927_AOI05_GRA_PRODUCT_v3.zip`: AOI 05, Grading, first product, version 3

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr927/emsr927-transportation/collection.json).
