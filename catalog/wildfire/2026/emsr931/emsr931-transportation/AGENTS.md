# emsr931-transportation: agent guide

EMSR931, Wildfire in Island of Brac, Croatia (Croatia), activated 2026-09-12. AOIs: 01 Podhume.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR931_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 750
- `product_type`: `GRA` 750
- `notation`: `Not Applicable` 750
- `det_method`: `Photo-interpretation` 750
- `damage_gra`: `No visible damage` 750
- `obj_type`: `211-Highways, Streets and Roads` 750
- `info`: `21124-Cart Track` 560; `21122-Local Road` 160; `21120-Primary Road` 16; `21121-Secondary Road` 14
- `dmg_src_name`: `WorldView-3` 750
- `or_src_name`: `Open Street Map` 750

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr931/emsr931-transportation/emsr931-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR931](../README.md).
- AOI outlines: `aoi_number` joins [emsr931-analysis-extent](../emsr931-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
