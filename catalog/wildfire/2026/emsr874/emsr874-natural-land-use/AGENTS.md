# emsr874-natural-land-use: agent guide

EMSR874, Wildfire in Rhineland-Palatinate, Germany (Germany), activated 2026-05-02. AOIs: 01 Friesenhagen.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR874_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 2
- `product_type`: `GRA` 2
- `notation`: `Not Applicable` 2
- `det_method`: `Automatic extraction` 2
- `damage_gra`: `Affected` 2
- `obj_type`: `3-Forests and Semi-natural Areas` 2
- `info`: `324-Transitional woodland shrub` 1; `313-Mixed forest` 1
- `dmg_src_name`: `Pleiades-1A-1B` 2
- `or_src_name`: `CLC` 2

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr874/emsr874-natural-land-use/emsr874-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR874](../README.md).
- AOI outlines: `aoi_number` joins [emsr874-analysis-extent](../emsr874-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
