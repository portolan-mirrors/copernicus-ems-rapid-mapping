# emsr908-natural-land-use: agent guide

EMSR908, Wildfires in Castilla y Leon, Spain and Norte, Portugal (Spain, Portugal), activated 2026-07-30. AOIs: 01 Fermoselle.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR908_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 4,991
- `product_type`: `GRA` 4,991
- `notation`: `Not Applicable` 4,991
- `det_method`: `Automatic extraction` 4,991
- `damage_gra`: `Affected` 4,991
- `obj_type`: `2-Agricultural Areas` 2,925; `3-Forests and Semi-natural Areas` 1,951; `998-Other` 115
- `info`: `211-Non-irrigated arable land` 929; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 800; `321-Natural grassland` 591; `324-Transitional woodland shrub` 579; `323-Sclerophyllous vegetation` 551; `231-Pastures` 407; `242-Complex cultivation patterns` 374; `221-Vineyards` 334; `311-Broad-leaved forest` 230; `998-Other` 115; `244-Agro-forestry areas` 81
- `dmg_src_name`: `SPOT-6-7` 4,991
- `or_src_name`: `CLC` 4,991

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr908/emsr908-natural-land-use/emsr908-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR908](../README.md).
- AOI outlines: `aoi_number` joins [emsr908-analysis-extent](../emsr908-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
