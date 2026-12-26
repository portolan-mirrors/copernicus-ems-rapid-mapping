# emsr746-natural-land-use: agent guide

EMSR746, Wildfire in Attica region, Greece (Greece), activated 2024-08-12. AOIs: 01 Varnavas.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR746_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 404
- `product_type`: `GRA` 404
- `notation`: `Not Applicable` 404
- `det_method`: `Automatic extraction` 404
- `damage_gra`: `Affected` 404
- `obj_type`: `2-Agricultural Areas` 214; `998-Other` 104; `3-Forests and Semi-natural Areas` 84; `4-Wetlands` 2
- `info`: `998-Other` 104; `242-Complex cultivation patterns` 82; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 45; `211-Non-irrigated arable land` 39; `324-Transitional woodland shrub` 30; `323-Sclerophyllous vegetation` 28; `223-Olive groves` 22; `333-Sparsely vegetated areas` 21; `221-Vineyards` 14; `231-Pastures` 11; `312-Coniferous forest` 4; `411-Inland marshes` 2; `313-Mixed forest` 1; `212-Permanently irrigated land` 1
- `dmg_src_name`: `GeoEye-1` 404
- `or_src_name`: `CLC` 404

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr746/emsr746-natural-land-use/emsr746-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR746](../README.md).
- AOI outlines: `aoi_number` joins [emsr746-analysis-extent](../emsr746-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
