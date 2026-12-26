# EMSR680 Flood in Slovenia: transportation

The transportation layers (`transportationL`, `transportationP`) of the Copernicus EMS Rapid Mapping activation [EMSR680](https://mapping.emergency.copernicus.eu/activations/EMSR680/), Flood in Slovenia (Flood, Slovenia): 447 features from 9 product package(s), AOI 05 Solcava, 06 Luce, 07 Ljubno, 09 Gornji Grad, 10 Vucja, 11 Verzej, 13 Dolnja Bistrica, 14 Podvolovljek, 15 Prevalje. Rows by `damage_gra`: Possibly damaged (260), Damaged (101), Destroyed (86). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR680. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR680] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr680-transportation.parquet` (GeoParquet), `emsr680-transportation.pmtiles` (tiles, layer `emsr680-transportation`), `styles/default.json`.

## Columns

32 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `long`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`. EMS publishes no meaning for `long`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (426), `transportationP` (21) |
| `product_type` | `GRA` (447) |
| `notation` | `Not Applicable` (447) |
| `det_method` | `Photo-interpretation` (447) |
| `damage_gra` | `Possibly damaged` (260), `Damaged` (101), `Destroyed` (86) |
| `obj_type` | `211-Highways, Streets and Roads` (394), `214-Bridges, Elevated Highways, Tunnels and Subways` (53) |
| `info` | `21124-Cart Track` (216), `21122-Local Road` (145), `2141-Bridges and elevated highways` (53), `21121-Secondary Road` (32) |
| `dmg_src_name` | `Aerial Imagery` (258), `Pleiades-1A-1B` (169), `WorldView-2` (11), `GeoEye-1` (9) |
| `or_src_name` | `Open Street Map` (394), `GeoEye-1` (30), `SPOT-6-7` (13), `Aerial Imagery` (5) |

## Provenance

From the EMS Rapid Mapping API record of EMSR680 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR680_AOI05_GRA_PRODUCT_v1.zip`: AOI 05, Grading, first product, version 1
- `EMSR680_AOI06_GRA_PRODUCT_v1.zip`: AOI 06, Grading, first product, version 1
- `EMSR680_AOI07_GRA_PRODUCT_v1.zip`: AOI 07, Grading, first product, version 1
- `EMSR680_AOI09_GRA_PRODUCT_v2.zip`: AOI 09, Grading, first product, version 2
- `EMSR680_AOI10_GRA_PRODUCT_v1.zip`: AOI 10, Grading, first product, version 1
- `EMSR680_AOI11_GRA_PRODUCT_v1.zip`: AOI 11, Grading, first product, version 1
- `EMSR680_AOI13_GRA_PRODUCT_v1.zip`: AOI 13, Grading, first product, version 1
- `EMSR680_AOI14_GRA_PRODUCT_v2.zip`: AOI 14, Grading, first product, version 2
- `EMSR680_AOI15_GRA_PRODUCT_v2.zip`: AOI 15, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr680/emsr680-transportation/collection.json).
