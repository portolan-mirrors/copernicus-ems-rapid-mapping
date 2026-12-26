# emsr907-natural-land-use: agent guide

EMSR907, Wildfires in Crete Island, Greece (Greece), activated 2026-07-30. AOIs: 01 Agia Galini.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR907_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 1,253
- `product_type`: `GRA` 1,253
- `notation`: `Not Applicable` 1,253
- `det_method`: `Automatic extraction` 1,253
- `damage_gra`: `Affected` 1,253
- `obj_type`: `2-Agricultural Areas` 735; `3-Forests and Semi-natural Areas` 495; `998-Other` 23
- `info`: `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 321; `223-Olive groves` 259; `321-Natural grassland` 230; `323-Sclerophyllous vegetation` 144; `242-Complex cultivation patterns` 108; `333-Sparsely vegetated areas` 96; `331-Beaches, dunes, and sand plains` 25; `211-Non-irrigated arable land` 24; `998-Other` 23; `231-Pastures` 12; `221-Vineyards` 11
- `dmg_src_name`: `WorldView-3` 1,253
- `or_src_name`: `CLC` 1,253

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr907/emsr907-natural-land-use/emsr907-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR907](../README.md).
- AOI outlines: `aoi_number` joins [emsr907-analysis-extent](../emsr907-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
