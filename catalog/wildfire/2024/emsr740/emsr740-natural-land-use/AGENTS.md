# emsr740-natural-land-use: agent guide

EMSR740, Wildfire in the Slavyanka Mountain, Bulgaria and Greece (Bulgaria), activated 2024-07-24. AOIs: 02 Karpelevo.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR740_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 122
- `product_type`: `GRA` 122
- `notation`: `Not Applicable` 122
- `det_method`: `Automatic extraction` 122
- `damage_gra`: `Affected` 122
- `obj_type`: `3-Forests and Semi-natural Areas` 117; `2-Agricultural Areas` 5
- `info`: `313-Mixed forest` 34; `324-Transitional woodland shrub` 33; `312-Coniferous forest` 23; `311-Broad-leaved forest` 14; `321-Natural grassland` 13; `242-Complex cultivation patterns` 3; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 2
- `dmg_src_name`: `Pleiades-1A-1B` 122
- `or_src_name`: `CLC` 122

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr740/emsr740-natural-land-use/emsr740-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR740](../README.md).
- AOI outlines: `aoi_number` joins [emsr740-analysis-extent](../emsr740-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
