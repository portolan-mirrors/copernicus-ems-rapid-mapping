# EMSR800 Flood in Lombardy - Italy: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR800](https://mapping.emergency.copernicus.eu/activations/EMSR800/), Flood in Lombardy - Italy (Flood, Italy; event 2025-04-17, activated 2025-04-18): 131 features from 1 product package(s), AOI 01 San Sebastiano da Po. Rows by `damage_gra`: No visible damage (126), Possibly damaged (4), Damaged (1). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR800. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR800] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr800-transportation.parquet` (GeoParquet), `emsr800-transportation.pmtiles` (tiles, layer `emsr800-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (131) |
| `product_type` | `GRA` (131) |
| `notation` | `Not Applicable` (131) |
| `det_method` | `Photo-interpretation` (131) |
| `damage_gra` | `No visible damage` (126), `Possibly damaged` (4), `Damaged` (1) |
| `obj_type` | `211-Highways, Streets and Roads` (111), `214-Bridges, Elevated Highways, Tunnels and Subways` (12), `212-Railways` (8) |
| `info` | `21124-Cart Track` (58), `21122-Local Road` (24), `21120-Primary Road` (21), `2141-Bridges and elevated highways` (12) |
| `dmg_src_name` | `Pleiades-1A-1B` (131) |
| `or_src_name` | `Open Street Map` (119), `WorldView-2` (12) |

## Provenance

From the EMS Rapid Mapping API record of EMSR800 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr800/emsr800-transportation/collection.json).
