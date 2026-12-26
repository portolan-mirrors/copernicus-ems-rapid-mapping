# Copernicus EMS Rapid Mapping: all areas of interest (the extent of each map set)

All areas of interest (the extent of each map set) of the public Copernicus EMS Rapid Mapping activations ([EMS portal](https://mapping.emergency.copernicus.eu/activations/)) in one GeoParquet file: only the `areaOfInterestA` rows of every activation collection of the analysis extent (AOI, image footprints, not analysed) family (the other layers of the family, such as image footprints and not-analysed areas, are in the per-activation collections), with the activation's category, countries, name and times on each row. Use it to query across activations, for example the areas mapped in one country and year. The `activation` column links each row to its activation subcatalog. Credit: Copernicus Emergency Management Service (© European Union, 2012-2026). Read [AGENTS.md](AGENTS.md).

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© European Union, 2012-2026); for the rows of one activation, its credit line (in its subcatalog README).

## Columns

33 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `category`, `subcategory`, `countries`, `activation_name`, `event_time`, `activation_time`, `activation_year`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `AREA_KM2`, `area`, `or_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../columns.md); types and meanings for machines: `table:columns`. EMS publishes no meaning for `AREA_KM2`.

| Column | Most rows here |
|---|---|
| `source_layer` | `areaOfInterestA` (2,061) |
| `product_type` | `DEL` (1,320), `GRA` (602), `FEP` (88), `REF` (50) |
| `obj_type` | `<null>` (2,061) |
| `or_src_name` | `<null>` (2,061) |
| `category` | `Flood` (908), `Wildfire` (787), `Storm` (186), `Earthquake` (142) |

## Provenance

Built by `tools/combine.py` from the GeoParquet of every activation collection of the family (see each collection's processing notes), with the activation fields of the API added; the row count must equal the sum of its inputs. Column names that differ only by case between packages are one column: `AREA_KM2` and `Area_km2`. PMTiles by tippecanoe. The backend answered an error for these packages, of a product type that holds this family elsewhere, so any rows of them are missing (see `manifest/skipped.json`): `EMSR680_AOI08_DEL_PRODUCT_v1.zip`, `EMSR683_AOI09_DEL_MONIT01_v2.zip`, `EMSR914_AOI01_GRA_PRODUCT_v2.zip`. The API gives an event time more than a year before the activation for EMSR661 (2003-05-14); the temporal extent uses the activation time for them, and their `event_time` values are kept as delivered.

Query recipes: [AGENTS.md](AGENTS.md).
