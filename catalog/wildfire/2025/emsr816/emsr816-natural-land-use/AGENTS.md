# emsr816-natural-land-use: agent guide

EMSR816, Wildfire in Albania (Albania), activated 2025-07-23. AOIs: 01 Gure Lure, 02 Dukat.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR816_AOI01_GRA_PRODUCT_v1.zip`, `EMSR816_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 1,365
- `product_type`: `GRA` 1,365
- `notation`: `Not Applicable` 1,365
- `det_method`: `Automatic extraction` 1,365
- `damage_gra`: `Affected` 1,365
- `obj_type`: `3-Forests and Semi-natural Areas` 1,336; `2-Agricultural Areas` 27; `998-Other` 2
- `info`: `312-Coniferous forest` 333; `321-Natural grassland` 255; `311-Broad-leaved forest` 248; `324-Transitional woodland shrub` 170; `323-Sclerophyllous vegetation` 152; `333-Sparsely vegetated areas` 86; `313-Mixed forest` 45; `322-Moors and heathland` 36; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 12; `334-Burnt areas` 6; `211-Non-irrigated arable land` 6; `231-Pastures` 5; `332-Bare rock` 5; `242-Complex cultivation patterns` 4; `998-Other` 2
- `dmg_src_name`: `Pleiades-1A-1B` 695; `SPOT-6-7` 670
- `or_src_name`: `CLC` 1,365

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr816/emsr816-natural-land-use/emsr816-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR816](../README.md).
- AOI outlines: `aoi_number` joins [emsr816-analysis-extent](../emsr816-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
