# emsr874-transportation: agent guide

EMSR874, Wildfire in Rhineland-Palatinate, Germany (Germany), activated 2026-05-02. AOIs: 01 Friesenhagen.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR874_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 237
- `product_type`: `GRA` 237
- `notation`: `Not Applicable` 237
- `det_method`: `Not Applicable` 237
- `damage_gra`: `No visible damage` 159; `Not Analysed` 78
- `obj_type`: `211-Highways, Streets and Roads` 237
- `info`: `21124-Cart Track` 195; `21122-Local Road` 36; `21121-Secondary Road` 6
- `dmg_src_name`: `Pleiades-1A-1B` 237
- `or_src_name`: `Open Street Map` 237

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr874/emsr874-transportation/emsr874-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR874](../README.md).
- AOI outlines: `aoi_number` joins [emsr874-analysis-extent](../emsr874-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
