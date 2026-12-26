# emsr734-facilities: agent guide

EMSR734, Tropical Cyclone BERYL-24, Caribbean and Central America. (Mexico, Saint Vincent and the Grenadines, Grenada, Barbados, Jamaica), activated 2024-07-01. AOIs: 04 Union Island, 09 Bequia, 12 Salt Savannah.

Layers `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR734_AOI04_GRA_PRODUCT_v3.zip`, `EMSR734_AOI09_GRA_PRODUCT_v2.zip`, `EMSR734_AOI12_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 5
- `product_type`: `GRA` 5
- `notation`: `Not Applicable` 5
- `det_method`: `Photo-interpretation` 5
- `damage_gra`: `Damaged` 3; `Destroyed` 1; `Possibly damaged` 1
- `obj_type`: `24-Other Civil Engineering Works` 3; `215-Harbours, waterways, dams and other waterworks` 1; `23-Complex Constructions on Industrial Sites` 1
- `info`: `2412-Other sport and recreation constructions` 3; `21513-Breakwater` 1; `2302-Power plant constructions` 1
- `dmg_src_name`: `WorldView-2` 3; `Pleiades-1A-1B` 2
- `or_src_name`: `Open Street Map` 5

`damage_gra` = `Damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr734/emsr734-facilities/emsr734-facilities.parquet')
WHERE "damage_gra" = 'Damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR734](../README.md).
- AOI outlines: `aoi_number` joins [emsr734-analysis-extent](../emsr734-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
