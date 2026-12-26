# emsr929-natural-land-use: agent guide

EMSR929, Wildfire in Trapezitsa Mountain, Greece (Greece), activated 2026-09-06. AOIs: 01 Konitsa.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR929_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 146
- `product_type`: `GRA` 146
- `notation`: `Not Applicable` 146
- `det_method`: `Automatic extraction` 146
- `damage_gra`: `Affected` 146
- `obj_type`: `3-Forests and Semi-natural Areas` 146
- `info`: `324-Transitional woodland shrub` 68; `312-Coniferous forest` 64; `323-Sclerophyllous vegetation` 14
- `dmg_src_name`: `Legion` 146
- `or_src_name`: `CLC` 146

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr929/emsr929-natural-land-use/emsr929-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR929](../README.md).
- AOI outlines: `aoi_number` joins [emsr929-analysis-extent](../emsr929-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
