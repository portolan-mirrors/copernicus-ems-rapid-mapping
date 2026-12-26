# emsr921-transportation: agent guide

EMSR921, Wildfire in Aragon, Spain (Spain), activated 2026-08-15. AOIs: 01 Santa Cruz del la Seros.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR921_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 3,699
- `product_type`: `GRA` 3,699
- `notation`: `Not Applicable` 3,699
- `det_method`: `Photo-interpretation` 3,699
- `damage_gra`: `No visible damage` 3,699
- `obj_type`: `211-Highways, Streets and Roads` 3,616; `212-Railways` 72; `213-Airfield` 11
- `info`: `21124-Cart Track` 1,673; `21122-Local Road` 1,566; `2111-Highways` 231; `21120-Primary Road` 89; `2121-Long-distance railways` 72; `21121-Secondary Road` 57; `2130-Airfield runways` 11
- `dmg_src_name`: `SPOT-6-7` 3,699
- `or_src_name`: `Open Street Map` 3,699

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr921/emsr921-transportation/emsr921-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR921](../README.md).
- AOI outlines: `aoi_number` joins [emsr921-analysis-extent](../emsr921-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
