# emsr931-natural-land-use: agent guide

EMSR931, Wildfire in Island of Brac, Croatia (Croatia), activated 2026-09-12. AOIs: 01 Podhume.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR931_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 1,176
- `product_type`: `GRA` 1,176
- `notation`: `Not Applicable` 1,176
- `det_method`: `Automatic extraction` 1,176
- `damage_gra`: `Affected` 1,176
- `obj_type`: `3-Forests and Semi-natural Areas` 866; `2-Agricultural Areas` 168; `998-Other` 142
- `info`: `324-Transitional woodland shrub` 277; `333-Sparsely vegetated areas` 245; `323-Sclerophyllous vegetation` 176; `998-Other` 142; `312-Coniferous forest` 99; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 84; `242-Complex cultivation patterns` 39; `313-Mixed forest` 38; `321-Natural grassland` 31; `223-Olive groves` 30; `231-Pastures` 15
- `dmg_src_name`: `WorldView-3` 1,176
- `or_src_name`: `CLC` 1,176

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr931/emsr931-natural-land-use/emsr931-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR931](../README.md).
- AOI outlines: `aoi_number` joins [emsr931-analysis-extent](../emsr931-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
