# emsr734-transportation: agent guide

EMSR734, Tropical Cyclone BERYL-24, Caribbean and Central America. (Mexico, Saint Vincent and the Grenadines, Grenada, Barbados, Jamaica), activated 2024-07-01. AOIs: 03 Petite Martinique, 04 Union Island, 06 Mayreau, 08 Mustique, 09 Bequia, 12 Salt Savannah, 17 Campeche.

Layers `transportationL`, `transportationA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR734_AOI03_GRA_PRODUCT_v1.zip`, `EMSR734_AOI04_GRA_PRODUCT_v3.zip`, `EMSR734_AOI06_GRA_PRODUCT_v3.zip`, `EMSR734_AOI08_GRA_PRODUCT_v1.zip`, `EMSR734_AOI09_GRA_PRODUCT_v2.zip`, `EMSR734_AOI12_GRA_PRODUCT_v2.zip`, `EMSR734_AOI17_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 177; `transportationA` 3
- `product_type`: `GRA` 180
- `notation`: `Not Applicable` 180
- `det_method`: `Photo-interpretation` 180
- `damage_gra`: `Possibly damaged` 112; `Damaged` 56; `Destroyed` 12
- `obj_type`: `211-Highways, Streets and Roads` 162; `215-Harbours, waterways, dams and other waterworksÂ ` (ends with U+00A0) 12; `213-Airfield` 6
- `info`: `21122-Local Road` 108; `21124-Cart Track` 44; `21511-Berthing Structure` 12; `21123-No Driveway` 10; `2130-Airfield runways` 6
- `dmg_src_name`: `Pleiades-1A-1B` 100; `WorldView-2` 77; `GeoEye-1` 3
- `or_src_name`: `Open Street Map` 159; `GeoEye-1` 11; `ESRI World Imagery` 10

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr734/emsr734-transportation/emsr734-transportation.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR734](../README.md).
- AOI outlines: `aoi_number` joins [emsr734-analysis-extent](../emsr734-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
