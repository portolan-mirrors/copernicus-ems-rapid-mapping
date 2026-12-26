# EMSR661 Storm in Myanmar: transportation

The transportation layers (`transportationL`, `transportationP`, `transportationA`) of the Copernicus EMS Rapid Mapping activation [EMSR661](https://mapping.emergency.copernicus.eu/activations/EMSR661/), Storm in Myanmar (Storm, Myanmar; activated 2023-05-12): 1,304 features from 7 product package(s), AOI 01 Sittwe City, 02 Kyaukpyu, 03 Ponnagyun, 04 Maungdaw, 05 Kyauktaw, 06 Mrauk, 07 Myebon. Rows by `damage_gra`: Damaged (675), Possibly damaged (591), Destroyed (38). Read [AGENTS.md](AGENTS.md) for the values and a query.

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

Credit: Copernicus Emergency Management Service (© 2023 European Union), EMSR661. [Licence](../../../../README.md#license), [column meanings](../../../../columns.md), [method](../../../../README.md#provenance). The API gives the event time 2003-05-14 06:00 UTC, more than a year before the activation; the temporal extent starts at the activation time instead. The `event_time` column of the combined collections keeps the delivered value.
