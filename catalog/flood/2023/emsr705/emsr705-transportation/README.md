# EMSR705 Flood in Tuscany region, Italy: transportation

The transportation layers (`transportationL`, `transportationP`) of the Copernicus EMS Rapid Mapping activation [EMSR705](https://mapping.emergency.copernicus.eu/activations/EMSR705/), Flood in Tuscany region, Italy (Flood, Italy): 184 features from 2 product package(s), AOI 04 Quarrata, 06 Montemurlo. Rows by `damage_gra`: Possibly damaged (139), Damaged (37), Destroyed (8). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR705. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR705] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr705-transportation.parquet` (GeoParquet), `emsr705-transportation.pmtiles` (tiles, layer `emsr705-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (183), `transportationP` (1) |
| `product_type` | `GRA` (184) |
| `notation` | `Not Applicable` (184) |
| `det_method` | `Photo-interpretation` (184) |
| `damage_gra` | `Possibly damaged` (139), `Damaged` (37), `Destroyed` (8) |
| `obj_type` | `211-Highways, Streets and Roads` (177), `212-Railways` (6), `214-Bridges, Elevated Highways, Tunnels and Subways` (1) |
| `info` | `21124-Cart Track` (90), `21122-Local Road` (75), `21121-Secondary Road` (11), `2121-Long-distance railways` (6) |
| `dmg_src_name` | `Pleiades-1A-1B` (184) |
| `or_src_name` | `Open Street Map` (166), `ESRI World Imagery` (18) |

## Provenance

From the EMS Rapid Mapping API record of EMSR705 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR705_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR705_AOI06_GRA_PRODUCT_v2.zip`: AOI 06, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr705/emsr705-transportation/collection.json).
