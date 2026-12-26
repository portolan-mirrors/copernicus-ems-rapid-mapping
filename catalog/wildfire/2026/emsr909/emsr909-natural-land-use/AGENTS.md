# emsr909-natural-land-use: agent guide

EMSR909, Wildfires in Viotia, Greece (Greece), activated 2026-07-31. AOIs: 01 Vilia.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR909_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 2,962
- `product_type`: `GRA` 2,962
- `notation`: `Not Applicable` 2,962
- `det_method`: `Automatic extraction` 2,962
- `damage_gra`: `Affected` 2,962
- `obj_type`: `3-Forests and Semi-natural Areas` 1,680; `2-Agricultural Areas` 1,091; `998-Other` 191
- `info`: `323-Sclerophyllous vegetation` 652; `223-Olive groves` 508; `324-Transitional woodland shrub` 415; `312-Coniferous forest` 389; `242-Complex cultivation patterns` 225; `998-Other` 191; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 150; `321-Natural grassland` 130; `211-Non-irrigated arable land` 126; `231-Pastures` 82; `333-Sparsely vegetated areas` 56; `334-Burnt areas` 37; `313-Mixed forest` 1
- `dmg_src_name`: `SPOT-6-7` 2,962
- `or_src_name`: `CLC` 2,962

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr909/emsr909-natural-land-use/emsr909-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR909](../README.md).
- AOI outlines: `aoi_number` joins [emsr909-analysis-extent](../emsr909-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
