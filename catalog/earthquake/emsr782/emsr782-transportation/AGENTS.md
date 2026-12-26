# emsr782-transportation: agent guide

EMSR782, Earthquake in Vanuatu (Vanuatu), activated 2024-12-17. AOIs: 01 Port Vila, 03 Rentapao, 05 Eton.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR782_AOI01_GRA_PRODUCT_v2.zip`, `EMSR782_AOI03_GRA_PRODUCT_v1.zip`, `EMSR782_AOI05_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 2,132
- `product_type`: `GRA` 2,132
- `notation`: `Not Applicable` 2,132
- `det_method`: `Photo-interpretation` 1,544; `Not Applicable` 588
- `damage_gra`: `No visible damage` 1,804; `Not Analysed` 319; `Damaged` 5; `Possibly damaged` 3; `Destroyed` 1
- `obj_type`: `211-Highways, Streets and Roads` 2,128; `213-Airfield` 4
- `info`: `21122-Local Road` 1,292; `21124-Cart Track` 718; `21121-Secondary Road` 99; `21120-Primary Road` 19; `2130-Airfield runways` 4
- `dmg_src_name`: `Pleiades Neo` 1,883; `GeoEye-1` 167; `Pleiades-1A-1B` 63; `Not Applicable` 19
- `or_src_name`: `Open Street Map` 2,125; `Pleiades Neo` 7

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr782/emsr782-transportation/emsr782-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR782](../README.md).
- AOI outlines: `aoi_number` joins [emsr782-analysis-extent](../emsr782-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
