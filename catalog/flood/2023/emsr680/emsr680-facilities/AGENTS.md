# emsr680-facilities: agent guide

EMSR680, Flood in Slovenia (Slovenia), activated 2023-08-04. AOIs: 06 Luce, 07 Ljubno, 14 Podvolovljek, 15 Prevalje.

Layers `facilitiesP`, `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR680_AOI06_GRA_PRODUCT_v1.zip`, `EMSR680_AOI07_GRA_PRODUCT_v1.zip`, `EMSR680_AOI14_GRA_PRODUCT_v2.zip`, `EMSR680_AOI15_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `facilitiesP` 5; `facilitiesA` 3
- `product_type`: `GRA` 8
- `notation`: `Not Applicable` 8
- `det_method`: `Photo-interpretation` 8
- `damage_gra`: `Damaged` 4; `Possibly damaged` 3; `Destroyed` 1
- `obj_type`: `215-Harbours, waterways, dams and other waterworks` 5; `24-Other Civil Engineering Works` 3
- `info`: `2152-Dams` 5; `2411-Sports grounds` 2; `2412-Other sport and recreation constructions` 1
- `dmg_src_name`: `Pleiades-1A-1B` 4; `Aerial Imagery` 4
- `or_src_name`: `Open Street Map` 3; `SPOT-6-7` 3; `Aerial Imagery` 2

`damage_gra` = `Damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr680/emsr680-facilities/emsr680-facilities.parquet')
WHERE "damage_gra" = 'Damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR680](../README.md).
- AOI outlines: `aoi_number` joins [emsr680-analysis-extent](../emsr680-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
