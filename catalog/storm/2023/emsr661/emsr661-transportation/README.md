# EMSR661 Storm in Myanmar: transportation

The transportation layers (`transportationL`, `transportationP`, `transportationA`) of the Copernicus EMS Rapid Mapping activation [EMSR661](https://mapping.emergency.copernicus.eu/activations/EMSR661/), Storm in Myanmar (Storm, Myanmar): 1,304 features from 7 product package(s), AOI 01 Sittwe City, 02 Kyaukpyu, 03 Ponnagyun, 04 Maungdaw, 05 Kyauktaw, 06 Mrauk, 07 Myebon. Rows by `damage_gra`: Damaged (675), Possibly damaged (591), Destroyed (38). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR661. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR661] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr661-transportation.parquet` (GeoParquet), `emsr661-transportation.pmtiles` (tiles, layer `emsr661-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (1,285), `transportationP` (18), `transportationA` (1) |
| `product_type` | `GRA` (1,304) |
| `notation` | `Not Applicable` (1,304) |
| `det_method` | `Photo-interpretation` (1,304) |
| `damage_gra` | `Damaged` (675), `Possibly damaged` (591), `Destroyed` (38) |
| `obj_type` | `211-Highways, Streets and Roads` (1,266), `214-Bridges, Elevated Highways, Tunnels and Subways` (19), `215-Harbours, waterways, dams and other waterworks` (10), `212-Railways` (9) |
| `info` | `21122-Local Road` (1,047), `21124-Cart Track` (197), `2141-Bridges and elevated highways` (19), `997-Not Applicable` (18) |
| `dmg_src_name` | `Pleiades-1A-1B` (1,275), `Pleiades Neo` (29) |
| `or_src_name` | `Open Street Map` (896), `WorldView-3` (266), `Pleiades-1A-1B` (141), `Not Applicable` (1) |

## Provenance

From the EMS Rapid Mapping API record of EMSR661 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`. The API gives the event time 2003-05-14 06:00 UTC, more than a year before the activation; the temporal extent starts at the activation time instead. The `event_time` column of the combined collections keeps the delivered value.

- `EMSR661_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR661_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR661_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR661_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR661_AOI05_GRA_PRODUCT_v1.zip`: AOI 05, Grading, first product, version 1
- `EMSR661_AOI06_GRA_PRODUCT_v1.zip`: AOI 06, Grading, first product, version 1
- `EMSR661_AOI07_GRA_PRODUCT_v1.zip`: AOI 07, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2023/emsr661/emsr661-transportation/collection.json).
