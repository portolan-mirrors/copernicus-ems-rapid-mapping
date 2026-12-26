# EMSR703 Tropical cyclone OTIS-23 in Acapulco, Mexico: transportation

The transportation layers (`transportationL`, `transportationP`) of the Copernicus EMS Rapid Mapping activation [EMSR703](https://mapping.emergency.copernicus.eu/activations/EMSR703/), Tropical cyclone OTIS-23 in Acapulco, Mexico (Storm, Mexico): 1,264 features from 4 product package(s), AOI 01 Acapulco Coast, 02 Acapulco Inland. Rows by `damage_gra`: Damaged (762), Possibly damaged (357), Destroyed (145). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR703. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR703] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr703-transportation.parquet` (GeoParquet), `emsr703-transportation.pmtiles` (tiles, layer `emsr703-transportation`), `styles/default.json`.

## Columns

32 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `LENGTH_KM`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`. EMS publishes no meaning for `LENGTH_KM`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (1,244), `transportationP` (20) |
| `product_type` | `GRA` (1,264) |
| `notation` | `Not Applicable` (1,264) |
| `det_method` | `Photo-interpretation` (1,264) |
| `damage_gra` | `Damaged` (762), `Possibly damaged` (357), `Destroyed` (145) |
| `obj_type` | `211-Highways, Streets and Roads` (1,244), `214-Bridges, Elevated Highways, Tunnels and Subways` (20) |
| `info` | `21122-Local Road` (1,136), `21124-Cart Track` (90), `2141-Bridges and elevated highways` (20), `21120-Primary Road` (12) |
| `dmg_src_name` | `Pleiades Neo` (1,228), `WorldView-3` (36) |
| `or_src_name` | `Open Street Map` (1,248), `ESRI World Imagery` (16) |

## Provenance

From the EMS Rapid Mapping API record of EMSR703 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR703_AOI01_GRA_MONIT01_v2.zip`: AOI 01, Grading, monitoring 1, version 2
- `EMSR703_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR703_AOI02_GRA_MONIT01_v2.zip`: AOI 02, Grading, monitoring 1, version 2
- `EMSR703_AOI02_GRA_PRODUCT_v2.zip`: AOI 02, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2023/emsr703/emsr703-transportation/collection.json).
