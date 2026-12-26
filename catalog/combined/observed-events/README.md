# Copernicus EMS Rapid Mapping: all observed events (flood, fire, landslide and other hazard extents)

All observed events (flood, fire, landslide and other hazard extents) of the public Copernicus EMS Rapid Mapping activations ([EMS portal](https://mapping.emergency.copernicus.eu/activations/)) in one GeoParquet file: the rows of every activation collection of the observed event (hazard extent) family, with the activation's category, countries, name and times on each row. Use it to query across activations, for example every flood delineation in one country and year. The `activation` column links each row to its activation subcatalog. Credit: Copernicus Emergency Management Service (© European Union, 2012-2026). Read [AGENTS.md](AGENTS.md).

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© European Union, 2012-2026); for the rows of one activation, its credit line (in its subcatalog README).

## Columns

36 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `category`, `subcategory`, `countries`, `activation_name`, `event_time`, `activation_time`, `activation_year`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `value`, `AREA_M2`, `AREA_HA`, `Shape_Leng`, `Shape_Area`, `aream2`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../columns.md); types and meanings for machines: `table:columns`. EMS publishes no meaning for `AREA_M2`, `AREA_HA`, `Shape_Leng`, `Shape_Area`, `aream2`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (1,525,335), `observedEventA` (1,087,136), `waterDepthA` (898,538), `modelledEventA` (292,314) |
| `product_type` | `DEL` (3,976,384), `GRA` (292,058), `FEP` (20,044), `GRM` (615) |
| `event_type` | `<null>` (2,598,973), `5-Flood` (1,057,020), `8-Wildfire` (595,598), `998-Other` (15,800) |
| `obj_desc` | `Estimated Flood Depth` (1,508,603), `Riverine flood` (957,363), `Water Depth` (898,538), `Forest Fire` (575,762) |
| `notation` | `<null>` (2,424,621), `Flooded area` (738,670), `Burnt area` (561,004), `Maximum flood extent` (261,311) |
| `det_method` | `Semi-automatic extraction` (2,745,482), `Modelling` (1,399,697), `Photo-interpretation` (91,107), `4` (35,602) |
| `dmg_src_name` | `Not Applicable` (3,143,934), `Legion` (199,242), `Sentinel-2` (191,072), `SPOT-6-7` (150,613) |
| `value` | `<null>` (1,864,613), `Below 0.50` (624,151), `0.50 - 1.00` (458,190), `0.15 - 0.50` (403,825) |
| `category` | `Flood` (3,499,255), `Wildfire` (595,597), `Storm` (192,419), `Earthquake` (1,578) |

## Provenance

Built by `tools/combine.py` from the GeoParquet of every activation collection of the family (see each collection's processing notes), with the activation fields of the API added; the row count must equal the sum of its inputs. Column names that differ only by case between packages are one column: `SHAPE_Area` and `Shape_Area`; `SHAPE_Leng` and `Shape_Leng`. PMTiles by tippecanoe. The backend answered an error for these packages, of a product type that holds this family elsewhere, so any rows of them are missing (see `manifest/skipped.json`): `EMSR680_AOI08_DEL_PRODUCT_v1.zip`, `EMSR683_AOI09_DEL_MONIT01_v2.zip`, `EMSR914_AOI01_GRA_PRODUCT_v2.zip`. The API gives an event time more than a year before the activation for EMSR661 (2003-05-14); the temporal extent uses the activation time for them, and their `event_time` values are kept as delivered.

Query recipes: [AGENTS.md](AGENTS.md).
