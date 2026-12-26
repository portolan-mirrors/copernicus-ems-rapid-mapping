# emsr672-natural-land-use: agent guide

EMSR672, Wildfire in Attica, Greece (Greece), activated 2023-07-17. AOIs: 01 Kouvaras.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR672_AOI01_GRA_PRODUCT_v3.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 112
- `product_type`: `GRA` 112
- `notation`: `Not Applicable` 112
- `det_method`: `Automatic extraction` 112
- `damage_gra`: `Affected` 112
- `obj_type`: `2-Agricultural Areas` 43; `3-Forests and Semi-natural Areas` 36; `998-Other` 33
- `info`: `998-Other` 33; `242-Complex cultivation patterns` 28; `323-Sclerophyllous vegetation` 18; `334-Burnt areas` 11; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 6; `333-Sparsely vegetated areas` 5; `223-Olive groves` 4; `221-Vineyards` 3; `231-Pastures` 2; `312-Coniferous forest` 2
- `dmg_src_name`: `Pleiades-1A-1B` 112
- `or_src_name`: `CLC` 112

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr672/emsr672-natural-land-use/emsr672-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR672](../README.md).
- AOI outlines: `aoi_number` joins [emsr672-analysis-extent](../emsr672-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
