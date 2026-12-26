# emsr680-crisis-information: agent guide

EMSR680, Flood in Slovenia (Slovenia), activated 2023-08-04. AOIs: 07 Ljubno, 13 Dolnja Bistrica, 14 Podvolovljek, 15 Prevalje.

Layers `ancillaryCrisisInfoP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR680_AOI07_GRA_PRODUCT_v1.zip`, `EMSR680_AOI13_GRA_PRODUCT_v1.zip`, `EMSR680_AOI14_GRA_PRODUCT_v2.zip`, `EMSR680_AOI15_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `ancillaryCrisisInfoP` 41
- `product_type`: `GRA` 41
- `obj_desc`: `Blocked road / interruption` 30; `Temporary camp` 11
- `notation`: `Not Applicable` 41
- `det_method`: `Photo-interpretation` 41
- `obj_type`: `Physical Barrier` 30; `Camp` 11
- `dmg_src_name`: `Pleiades-1A-1B` 19; `Not Applicable` 11; `Aerial Imagery` 11
- `or_src_name`: `Aerial Imagery` 22; `Pleiades-1A-1B` 19

`obj_desc` = `Blocked road / interruption` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr680/emsr680-crisis-information/emsr680-crisis-information.parquet')
WHERE "obj_desc" = 'Blocked road / interruption'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR680](../README.md).
- AOI outlines: `aoi_number` joins [emsr680-analysis-extent](../emsr680-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
