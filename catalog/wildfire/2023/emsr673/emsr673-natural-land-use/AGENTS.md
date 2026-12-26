# emsr673-natural-land-use: agent guide

EMSR673, Wildfire in western Attica, Greece (Greece), activated 2023-07-18. AOIs: 01 Panakto.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR673_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 166
- `product_type`: `GRA` 166
- `notation`: `Not Applicable` 166
- `det_method`: `Automatic extraction` 166
- `damage_gra`: `Affected` 166
- `obj_type`: `3-Forests and Semi-natural Areas` 88; `2-Agricultural Areas` 55; `998-Other` 23
- `info`: `323-Sclerophyllous vegetation` 38; `242-Complex cultivation patterns` 24; `998-Other` 23; `324-Transitional woodland shrub` 20; `312-Coniferous forest` 14; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 11; `231-Pastures` 8; `321-Natural grassland` 8; `211-Non-irrigated arable land` 8; `313-Mixed forest` 5; `223-Olive groves` 4; `333-Sparsely vegetated areas` 3
- `dmg_src_name`: `WorldView-2` 166
- `or_src_name`: `CLC` 166

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr673/emsr673-natural-land-use/emsr673-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR673](../README.md).
- AOI outlines: `aoi_number` joins [emsr673-analysis-extent](../emsr673-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
