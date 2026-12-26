# emsr861-transportation: agent guide

EMSR861, Storm Kristin and Flooding in Central Portugal, Galicia and Andalusia, Spain (Spain, Portugal), activated 2026-01-28. AOIs: 22 Cartajima, 23 Grazalema, 24 Jimera de Libar, 25 Alcala del Valle.

Layers `transportationL`, `transportationP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR861_AOI22_GRA_PRODUCT_v1.zip`, `EMSR861_AOI23_GRA_PRODUCT_v1.zip`, `EMSR861_AOI24_GRA_PRODUCT_v1.zip`, `EMSR861_AOI25_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 680; `transportationP` 1
- `product_type`: `GRA` 681
- `notation`: `Not Applicable` 681
- `det_method`: `Photo-interpretation` 681
- `damage_gra`: `No visible damage` 630; `Possibly damaged` 33; `Damaged` 15; `Not Analysed` 2; `Destroyed` 1
- `obj_type`: `211-Highways, Streets and Roads` 674; `212-Railways` 6; `214-Bridges, Elevated Highways, Tunnels and Subways` 1
- `info`: `21122-Local Road` 419; `21124-Cart Track` 235; `21121-Secondary Road` 18; `2121-Long-distance railways` 6; `21120-Primary Road` 2; `2141-Bridges and elevated highways` 1
- `dmg_src_name`: `Legion` 504; `Pleiades-1A-1B` 177
- `or_src_name`: `Open Street Map` 672; `WorldView-3` 6; `Legion` 3

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr861/emsr861-transportation/emsr861-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR861](../README.md).
- AOI outlines: `aoi_number` joins [emsr861-analysis-extent](../emsr861-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
