# emsr671-natural-land-use: agent guide

EMSR671, Wildfire in La Palma, Spain (Spain), activated 2023-07-15. AOIs: 01 Puntagorda.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR671_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 86
- `product_type`: `GRA` 86
- `notation`: `Not Applicable` 86
- `det_method`: `Automatic extraction` 86
- `damage_gra`: `Affected` 86
- `obj_type`: `3-Forests and Semi-natural Areas` 58; `2-Agricultural Areas` 28
- `info`: `332-Bare rock` 20; `312-Coniferous forest` 16; `323-Sclerophyllous vegetation` 13; `221-Vineyards` 13; `242-Complex cultivation patterns` 10; `333-Sparsely vegetated areas` 5; `324-Transitional woodland shrub` 4; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 3; `211-Non-irrigated arable land` 2
- `dmg_src_name`: `Pleiades-1A-1B` 86
- `or_src_name`: `CLC` 86

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr671/emsr671-natural-land-use/emsr671-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR671](../README.md).
- AOI outlines: `aoi_number` joins [emsr671-analysis-extent](../emsr671-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
