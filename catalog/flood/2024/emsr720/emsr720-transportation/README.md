# EMSR720 Flood in Rio Grande Do Sul State, Brazil: transportation

The transportation layers (`transportationL`, `transportationP`) of the Copernicus EMS Rapid Mapping activation [EMSR720](https://mapping.emergency.copernicus.eu/activations/EMSR720/), Flood in Rio Grande Do Sul State, Brazil (Flood, Brazil): 1,082 features from 8 product package(s), AOI 01 Guapore, 02 Encantado, 03 Roca Sales, 04 Das Antas Dam, 05 Santa Tereza. Rows by `damage_gra`: Possibly damaged (492), Damaged (301), Destroyed (289). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR720. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR720] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr720-transportation.parquet` (GeoParquet), `emsr720-transportation.pmtiles` (tiles, layer `emsr720-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (1,081), `transportationP` (1) |
| `product_type` | `GRA` (1,082) |
| `notation` | `Not Applicable` (1,082) |
| `det_method` | `Photo-interpretation` (1,082) |
| `damage_gra` | `Possibly damaged` (492), `Damaged` (301), `Destroyed` (289) |
| `obj_type` | `211-Highways, Streets and Roads` (1,035), `212-Railways` (42), `214-Bridges, Elevated Highways, Tunnels and Subways` (5) |
| `info` | `21122-Local Road` (424), `21124-Cart Track` (417), `21120-Primary Road` (127), `2121-Long-distance railways` (42) |
| `dmg_src_name` | `Pleiades Neo` (790), `WorldView-3` (148), `GeoEye-1` (144) |
| `or_src_name` | `Open Street Map` (1,076), `ESRI World Imagery` (6) |

## Provenance

From the EMS Rapid Mapping API record of EMSR720 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR720_AOI01_GRA_MONIT01_v1.zip`: AOI 01, Grading, monitoring 1, version 1
- `EMSR720_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR720_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR720_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR720_AOI04_GRA_MONIT01_v1.zip`: AOI 04, Grading, monitoring 1, version 1
- `EMSR720_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR720_AOI05_GRA_MONIT01_v3.zip`: AOI 05, Grading, monitoring 1, version 3
- `EMSR720_AOI05_GRA_PRODUCT_v2.zip`: AOI 05, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr720/emsr720-transportation/collection.json).
