# EMSR664 Flood in Italy: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR664](https://mapping.emergency.copernicus.eu/activations/EMSR664/), Flood in Italy (Flood, Italy): 9,585 features from 8 product package(s), AOI 01 Forlì, 02 Lugo, 03 Castel Bolognese, 04 Faenza, 05 Cesena, 06 Budrio, 07 Ravenna, 08 Montalbano. Rows by `damage_gra`: Possibly damaged (8,040), Damaged (1,540), Destroyed (5). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR664. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR664] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr664-transportation.parquet` (GeoParquet), `emsr664-transportation.pmtiles` (tiles, layer `emsr664-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (9,585) |
| `product_type` | `GRA` (9,585) |
| `notation` | `Not Applicable` (9,585) |
| `det_method` | `Photo-interpretation` (9,579), `Not Applicable` (6) |
| `damage_gra` | `Possibly damaged` (8,040), `Damaged` (1,540), `Destroyed` (5) |
| `obj_type` | `211-Highways, Streets and Roads` (9,303), `212-Railways` (281), `214-Bridges, Elevated Highways, Tunnels and Subways` (1) |
| `info` | `21122-Local Road` (5,828), `21124-Cart Track` (1,585), `21121-Secondary Road` (920), `21120-Primary Road` (834) |
| `dmg_src_name` | `Pleiades-1A-1B` (9,260), `SPOT-6-7` (193), `WorldView-2` (124), `Drone Imagery` (6) |
| `or_src_name` | `Open Street Map` (9,578), `Pleiades-1A-1B` (7) |

## Provenance

From the EMS Rapid Mapping API record of EMSR664 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR664_AOI01_GRA_PRODUCT_v2.zip`: AOI 01, Grading, first product, version 2
- `EMSR664_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR664_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR664_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR664_AOI05_GRA_PRODUCT_v2.zip`: AOI 05, Grading, first product, version 2
- `EMSR664_AOI06_GRA_PRODUCT_v1.zip`: AOI 06, Grading, first product, version 1
- `EMSR664_AOI07_GRA_PRODUCT_v2.zip`: AOI 07, Grading, first product, version 2
- `EMSR664_AOI08_GRA_PRODUCT_v1.zip`: AOI 08, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr664/emsr664-transportation/collection.json).
