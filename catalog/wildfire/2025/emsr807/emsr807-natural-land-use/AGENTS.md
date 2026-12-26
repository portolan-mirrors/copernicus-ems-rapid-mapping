# emsr807-natural-land-use: agent guide

EMSR807, Wildfire in Greece (Greece), activated 2025-06-26. AOIs: 01 Thymari.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR807_AOI01_GRA_MONIT01_v2.zip`, `EMSR807_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 101
- `product_type`: `GRA` 101
- `notation`: `Not Applicable` 101
- `det_method`: `Automatic extraction` 101
- `damage_gra`: `Affected` 101
- `obj_type`: `998-Other` 51; `3-Forests and Semi-natural Areas` 33; `2-Agricultural Areas` 17
- `info`: `998-Other` 51; `323-Sclerophyllous vegetation` 21; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 15; `333-Sparsely vegetated areas` 12; `242-Complex cultivation patterns` 2
- `dmg_src_name`: `SPOT-6-7` 56; `GeoEye-1` 45
- `or_src_name`: `CLC` 101

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr807/emsr807-natural-land-use/emsr807-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR807](../README.md).
- AOI outlines: `aoi_number` joins [emsr807-analysis-extent](../emsr807-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
