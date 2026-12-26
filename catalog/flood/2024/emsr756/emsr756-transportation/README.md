# EMSR756 Flood in South West Poland: transportation

The transportation layers (`transportationL`, `transportationP`) of the Copernicus EMS Rapid Mapping activation [EMSR756](https://mapping.emergency.copernicus.eu/activations/EMSR756/), Flood in South West Poland (Flood, Poland, Czechia): 1,012 features from 9 product package(s), AOI 13 Klodzko, 15 Paczkow, 16 Nysa city, 17 Kamieniec Zabkowicki, 18 Ladek Zdroj, 19 Stronie Slaskie, 20 Glucholazy. Rows by `damage_gra`: Possibly damaged (606), Damaged (239), Destroyed (167). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR756. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR756] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr756-transportation.parquet` (GeoParquet), `emsr756-transportation.pmtiles` (tiles, layer `emsr756-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (1,009), `transportationP` (3) |
| `product_type` | `GRA` (1,012) |
| `notation` | `Not Applicable` (1,012) |
| `det_method` | `Photo-interpretation` (1,011), `Not Applicable` (1) |
| `damage_gra` | `Possibly damaged` (606), `Damaged` (239), `Destroyed` (167) |
| `obj_type` | `211-Highways, Streets and Roads` (997), `212-Railways` (10), `214-Bridges, Elevated Highways, Tunnels and Subways` (5) |
| `info` | `21122-Local Road` (492), `21123-No Driveway` (265), `21124-Cart Track` (170), `21120-Primary Road` (47) |
| `dmg_src_name` | `GeoEye-1` (816), `WorldView-3` (196) |
| `or_src_name` | `Open Street Map` (1,006), `WorldView-3` (3), `PlanetScope` (3) |

## Provenance

From the EMS Rapid Mapping API record of EMSR756 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR756_AOI13_GRA_PRODUCT_v1.zip`: AOI 13, Grading, first product, version 1
- `EMSR756_AOI15_GRA_MONIT01_v1.zip`: AOI 15, Grading, monitoring 1, version 1
- `EMSR756_AOI15_GRA_PRODUCT_v1.zip`: AOI 15, Grading, first product, version 1
- `EMSR756_AOI16_GRA_PRODUCT_v1.zip`: AOI 16, Grading, first product, version 1
- `EMSR756_AOI17_GRA_PRODUCT_v1.zip`: AOI 17, Grading, first product, version 1
- `EMSR756_AOI18_GRA_PRODUCT_v1.zip`: AOI 18, Grading, first product, version 1
- `EMSR756_AOI19_GRA_MONIT01_v1.zip`: AOI 19, Grading, monitoring 1, version 1
- `EMSR756_AOI19_GRA_PRODUCT_v1.zip`: AOI 19, Grading, first product, version 1
- `EMSR756_AOI20_GRA_PRODUCT_v1.zip`: AOI 20, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr756/emsr756-transportation/collection.json).
