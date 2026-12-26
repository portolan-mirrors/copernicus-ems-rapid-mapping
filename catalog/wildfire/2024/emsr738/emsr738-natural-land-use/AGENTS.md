# emsr738-natural-land-use: agent guide

EMSR738, Wildfire in Bulgaria (Bulgaria), activated 2024-07-18. AOIs: 01 Gorska Polyana.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR738_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 747
- `product_type`: `GRA` 747
- `notation`: `Not Applicable` 747
- `det_method`: `Automatic extraction` 747
- `damage_gra`: `Affected` 747
- `obj_type`: `3-Forests and Semi-natural Areas` 429; `2-Agricultural Areas` 286; `998-Other` 32
- `info`: `311-Broad-leaved forest` 210; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 176; `324-Transitional woodland shrub` 115; `211-Non-irrigated arable land` 98; `321-Natural grassland` 80; `998-Other` 32; `313-Mixed forest` 22; `242-Complex cultivation patterns` 12; `312-Coniferous forest` 2
- `dmg_src_name`: `WorldView-3` 747
- `or_src_name`: `CLC` 747

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr738/emsr738-natural-land-use/emsr738-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR738](../README.md).
- AOI outlines: `aoi_number` joins [emsr738-analysis-extent](../emsr738-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
