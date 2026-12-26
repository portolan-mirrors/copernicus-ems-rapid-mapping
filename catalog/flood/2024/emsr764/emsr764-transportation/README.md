# EMSR764 Flood in Lower Austria, Austria: transportation

The transportation layers (`transportationL`, `transportationP`) of the Copernicus EMS Rapid Mapping activation [EMSR764](https://mapping.emergency.copernicus.eu/activations/EMSR764/), Flood in Lower Austria, Austria (Flood, Austria): 98 features from 5 product package(s), AOI 01 Mank, 02 Lilienfeld, 03 Gaming, 04 Frankenfels. Rows by `damage_gra`: Possibly damaged (67), Damaged (21), Destroyed (10). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR764. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR764] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr764-transportation.parquet` (GeoParquet), `emsr764-transportation.pmtiles` (tiles, layer `emsr764-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (94), `transportationP` (4) |
| `product_type` | `GRA` (98) |
| `notation` | `Not Applicable` (98) |
| `det_method` | `Photo-interpretation` (98) |
| `damage_gra` | `Possibly damaged` (67), `Damaged` (21), `Destroyed` (10) |
| `obj_type` | `211-Highways, Streets and Roads` (88), `212-Railways` (6), `214-Bridges, Elevated Highways, Tunnels and Subways` (4) |
| `info` | `21124-Cart Track` (49), `21122-Local Road` (27), `21123-No Driveway` (8), `2121-Long-distance railways` (6) |
| `dmg_src_name` | `WorldView-3` (89), `Pleiades-1A-1B` (9) |
| `or_src_name` | `Open Street Map` (94), `PlanetScope` (4) |

## Provenance

From the EMS Rapid Mapping API record of EMSR764 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR764_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR764_AOI02_GRA_PRODUCT_v2.zip`: AOI 02, Grading, first product, version 2
- `EMSR764_AOI03_GRA_PRODUCT_v2.zip`: AOI 03, Grading, first product, version 2
- `EMSR764_AOI04_GRA_MONIT01_v1.zip`: AOI 04, Grading, monitoring 1, version 1
- `EMSR764_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr764/emsr764-transportation/collection.json).
