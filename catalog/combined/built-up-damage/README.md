# Copernicus EMS Rapid Mapping: all built-up areas and their damage grading

All built-up areas and their damage grading of the public Copernicus EMS Rapid Mapping activations ([EMS portal](https://mapping.emergency.copernicus.eu/activations/)) in one GeoParquet file: the rows of every activation collection of the built-up areas and damage family, with the activation's category, countries, name and times on each row. Use it to query across activations, for example the buildings graded destroyed in one country and year. The `activation` column links each row to its activation subcatalog. Credit: Copernicus Emergency Management Service (© European Union, 2012-2026). Read [AGENTS.md](AGENTS.md).

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© European Union, 2012-2026); for the rows of one activation, its credit line (in its subcatalog README).

## Columns

42 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `category`, `subcategory`, `countries`, `activation_name`, `event_time`, `activation_time`, `activation_year`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `real`, `Area_m2`, `or_src_charter_id`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../columns.md); types and meanings for machines: `table:columns`. EMS publishes no meaning for `Area_m2`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (738,312), `builtUpA` (42,050) |
| `product_type` | `GRA` (445,573), `REF` (334,789) |
| `notation` | `Building point` (738,310), `Building block` (41,999), `Not Applicable` (41), `Built up area` (7) |
| `det_method` | `Photo-interpretation` (642,746), `Not Applicable` (119,959), `Semi-automatic extraction` (17,656), `Automatic extraction` (1) |
| `damage_gra` | `<null>` (334,789), `Possibly damaged` (211,284), `Damaged` (138,794), `Destroyed` (95,495) |
| `obj_type` | `11-Residential Buildings` (624,186), `995-Unclassified` (112,067), `12-Non-residential Buildings` (44,109) |
| `info` | `997-Not Applicable` (740,226), `127-Other non-residential buildings` (24,074), `1272-Buildings used as places of worship and for religious activities` (3,757), `1251-Industrial buildings` (2,915) |
| `dmg_src_name` | `Not Applicable` (334,790), `Pleiades-1A-1B` (138,469), `Legion` (108,900), `GeoEye-1` (69,045) |
| `or_src_name` | `Open Street Map` (202,224), `Pleiades Neo` (192,874), `ESRI World Imagery` (119,184), `WorldView-2` (92,152) |
| `category` | `Earthquake` (330,509), `Storm` (262,897), `Flood` (157,660), `Wildfire` (27,694) |

## Provenance

Built by `tools/combine.py` from the GeoParquet of every activation collection of the family (see each collection's processing notes), with the activation fields of the API added; the row count must equal the sum of its inputs. PMTiles by tippecanoe. The backend answered an error for these packages, of a product type that holds this family elsewhere, so any rows of them are missing (see `manifest/skipped.json`): `EMSR914_AOI01_GRA_PRODUCT_v2.zip`. The API gives an event time more than a year before the activation for EMSR661 (2003-05-14); the temporal extent uses the activation time for them, and their `event_time` values are kept as delivered.

Query recipes: [AGENTS.md](AGENTS.md).
