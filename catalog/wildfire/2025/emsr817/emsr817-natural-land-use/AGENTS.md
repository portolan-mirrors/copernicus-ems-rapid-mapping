# emsr817-natural-land-use: agent guide

EMSR817, Wildfires in Castilla y Leon Spain (Spain), activated 2025-07-24. AOIs: 01 Navaluenga.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR817_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 632
- `product_type`: `GRA` 632
- `notation`: `Not Applicable` 632
- `det_method`: `Automatic extraction` 632
- `damage_gra`: `Affected` 632
- `obj_type`: `3-Forests and Semi-natural Areas` 515; `2-Agricultural Areas` 117
- `info`: `311-Broad-leaved forest` 158; `323-Sclerophyllous vegetation` 113; `321-Natural grassland` 109; `324-Transitional woodland shrub` 80; `231-Pastures` 70; `313-Mixed forest` 55; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 31; `221-Vineyards` 16
- `dmg_src_name`: `Pleiades-1A-1B` 632
- `or_src_name`: `CLC` 632

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr817/emsr817-natural-land-use/emsr817-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR817](../README.md).
- AOI outlines: `aoi_number` joins [emsr817-analysis-extent](../emsr817-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
