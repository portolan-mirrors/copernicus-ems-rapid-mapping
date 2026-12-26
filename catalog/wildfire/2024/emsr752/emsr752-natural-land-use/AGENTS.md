# emsr752-natural-land-use: agent guide

EMSR752, Wildfires in Saxony-Anhalt, Germany (Germany), activated 2024-09-07. AOIs: 01 Wernigerode, 02 Oranienbaum.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR752_AOI01_GRA_PRODUCT_v1.zip`, `EMSR752_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 122
- `product_type`: `GRA` 122
- `notation`: `Not Applicable` 122
- `det_method`: `Automatic extraction` 122
- `damage_gra`: `Affected` 122
- `obj_type`: `3-Forests and Semi-natural Areas` 122
- `info`: `312-Coniferous forest` 116; `324-Transitional woodland shrub` 4; `313-Mixed forest` 2
- `dmg_src_name`: `GeoEye-1` 111; `WorldView-2` 11
- `or_src_name`: `CLC` 122

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr752/emsr752-natural-land-use/emsr752-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR752](../README.md).
- AOI outlines: `aoi_number` joins [emsr752-analysis-extent](../emsr752-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
