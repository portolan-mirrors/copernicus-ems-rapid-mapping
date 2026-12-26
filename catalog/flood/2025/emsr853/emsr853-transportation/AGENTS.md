# emsr853-transportation: agent guide

EMSR853, Flood in  Bolivia (Bolivia), activated 2025-12-16. AOIs: 04 El Torno, 06 Montero.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR853_AOI04_GRA_MONIT01_v1.zip`, `EMSR853_AOI04_GRA_PRODUCT_v1.zip`, `EMSR853_AOI06_GRA_MONIT01_v1.zip`, `EMSR853_AOI06_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 13,108
- `product_type`: `GRA` 13,108
- `notation`: `Not Applicable` 13,108
- `det_method`: `Photo-interpretation` 9,812; `Not Applicable` 3,296
- `damage_gra`: `No visible damage` 10,327; `Not Analysed` 1,850; `Possibly damaged` 931
- `obj_type`: `211-Highways, Streets and Roads` 13,050; `212-Railways` 58
- `info`: `21122-Local Road` 10,294; `21124-Cart Track` 2,400; `2111-Highways` 218; `21121-Secondary Road` 72; `21120-Primary Road` 66; `2121-Long-distance railways` 58
- `dmg_src_name`: `Legion` 6,562; `WorldView-3` 5,077; `Pleiades-1A-1B` 1,469
- `or_src_name`: `Open Street Map` 13,108

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr853/emsr853-transportation/emsr853-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR853](../README.md).
- AOI outlines: `aoi_number` joins [emsr853-analysis-extent](../emsr853-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
