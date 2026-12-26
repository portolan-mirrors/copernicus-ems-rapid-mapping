# emsr928-transportation: agent guide

EMSR928, Storm in Lombardy, Italy (Italy), activated 2026-09-02. AOIs: 01 Spino d'Adda, 02 Cremona, 03 Sospiro, 04 Piadena.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR928_AOI01_GRA_MONIT01_v1.zip`, `EMSR928_AOI01_GRA_PRODUCT_v1.zip`, `EMSR928_AOI02_GRA_MONIT01_v1.zip`, `EMSR928_AOI02_GRA_PRODUCT_v1.zip`, `EMSR928_AOI03_GRA_MONIT01_v2.zip`, `EMSR928_AOI04_GRA_MONIT01_v1.zip`, `EMSR928_AOI04_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `transportationL` 10,696
- `product_type`: `GRA` 10,696
- `notation`: `Not Applicable` 10,696
- `det_method`: `Photo-interpretation` 9,724; `Not Applicable` 972
- `damage_gra`: `No visible damage` 10,696
- `obj_type`: `211-Highways, Streets and Roads` 9,977; `212-Railways` 709; `213-Airfield` 10
- `info`: `21122-Local Road` 6,652; `21124-Cart Track` 1,918; `2121-Long-distance railways` 705; `21120-Primary Road` 551; `21121-Secondary Road` 550; `2111-Highways` 306; `2130-Airfield runways` 10; `21210-Railway Yard` 4
- `dmg_src_name`: `Plane Imagery` 5,553; `Legion` 4,581; `Pleiades-1A-1B` 562
- `or_src_name`: `Open Street Map` 10,692; `Plane Imagery` 4

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2026/emsr928/emsr928-transportation/emsr928-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR928](../README.md).
- AOI outlines: `aoi_number` joins [emsr928-analysis-extent](../emsr928-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
