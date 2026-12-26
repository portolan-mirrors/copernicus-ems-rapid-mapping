# emsr930-transportation: agent guide

EMSR930, Storm in Basilicata, Italy. (Italy), activated 2026-09-07. AOIs: 01 Policoro, 02 Scanzano Jonico.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR930_AOI01_GRA_MONIT01_v1.zip`, `EMSR930_AOI01_GRA_PRODUCT_v1.zip`, `EMSR930_AOI02_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `transportationL` 4,213
- `product_type`: `GRA` 4,213
- `notation`: `Not Applicable` 4,213
- `det_method`: `Photo-interpretation` 3,603; `Not Applicable` 610
- `damage_gra`: `No visible damage` 3,613; `Not Analysed` 600
- `obj_type`: `211-Highways, Streets and Roads` 4,142; `212-Railways` 69; `213-Airfield` 2
- `info`: `21122-Local Road` 2,765; `21124-Cart Track` 1,104; `2111-Highways` 181; `2121-Long-distance railways` 69; `21120-Primary Road` 66; `21121-Secondary Road` 26; `2130-Airfield runways` 2
- `dmg_src_name`: `Legion` 2,413; `WorldView-3` 1,800
- `or_src_name`: `Open Street Map` 4,213

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2026/emsr930/emsr930-transportation/emsr930-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR930](../README.md).
- AOI outlines: `aoi_number` joins [emsr930-analysis-extent](../emsr930-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
