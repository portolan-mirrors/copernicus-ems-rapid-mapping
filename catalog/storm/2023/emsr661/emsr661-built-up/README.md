# EMSR661 Storm in Myanmar: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR661](https://mapping.emergency.copernicus.eu/activations/EMSR661/), Storm in Myanmar (Storm, Myanmar; activated 2023-05-12): 28,208 features from 7 product package(s), AOI 01 Sittwe City, 02 Kyaukpyu, 03 Ponnagyun, 04 Maungdaw, 05 Kyauktaw, 06 Mrauk, 07 Myebon. Rows by `damage_gra`: Damaged (13,695), Destroyed (10,830), Possibly damaged (3,683). Read [AGENTS.md](AGENTS.md) for the values and a query.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (28,208) |
| `product_type` | `GRA` (28,208) |
| `notation` | `Building point` (28,208) |
| `det_method` | `Photo-interpretation` (27,999), `Not Applicable` (209) |
| `damage_gra` | `Damaged` (13,695), `Destroyed` (10,830), `Possibly damaged` (3,683) |
| `obj_type` | `995-Unclassified` (22,629), `11-Residential Buildings` (4,940), `12-Non-residential Buildings` (639) |
| `info` | `997-Not Applicable` (27,872), `1263-School, university and research buildings` (212), `127-Other non-residential buildings` (68), `125-Industrial buildings and warehouses` (33) |
| `dmg_src_name` | `Pleiades-1A-1B` (26,142), `Pleiades Neo` (2,066) |
| `or_src_name` | `WorldView-3` (19,849), `Pleiades-1A-1B` (3,983), `Open Street Map` (2,310), `Pleiades Neo` (2,066) |

Credit: Copernicus Emergency Management Service (© 2023 European Union), EMSR661. [Licence](../../../../README.md#license), [column meanings](../../../../columns.md), [method](../../../../README.md#provenance). The API gives the event time 2003-05-14 06:00 UTC, more than a year before the activation; the temporal extent starts at the activation time instead. The `event_time` column of the combined collections keeps the delivered value.
