# emsr910-transportation: agent guide

EMSR910, Wildfire in Achaia, Greece (Greece), activated 2026-08-01. AOIs: 01 Kamares.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR910_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 853
- `product_type`: `GRA` 853
- `notation`: `Not Applicable` 853
- `det_method`: `Photo-interpretation` 853
- `damage_gra`: `No visible damage` 853
- `obj_type`: `211-Highways, Streets and Roads` 848; `212-Railways` 5
- `info`: `21122-Local Road` 523; `21124-Cart Track` 209; `21120-Primary Road` 53; `2111-Highways` 33; `21121-Secondary Road` 30; `2121-Long-distance railways` 5
- `dmg_src_name`: `Legion` 853
- `or_src_name`: `Open Street Map` 853

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr910/emsr910-transportation/emsr910-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR910](../README.md).
- AOI outlines: `aoi_number` joins [emsr910-analysis-extent](../emsr910-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
