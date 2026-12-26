# emsr875-natural-land-use: agent guide

EMSR875, Wildfire in Bavaria, Germany (Germany), activated 2026-05-05. AOIs: 01 Sauruesselkopf.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR875_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 21
- `product_type`: `GRA` 21
- `notation`: `Not Applicable` 21
- `det_method`: `Automatic extraction` 21
- `damage_gra`: `Affected` 21
- `obj_type`: `3-Forests and Semi-natural Areas` 21
- `info`: `313-Mixed forest` 21
- `dmg_src_name`: `Legion` 21
- `or_src_name`: `CLC` 21

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr875/emsr875-natural-land-use/emsr875-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR875](../README.md).
- AOI outlines: `aoi_number` joins [emsr875-analysis-extent](../emsr875-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
