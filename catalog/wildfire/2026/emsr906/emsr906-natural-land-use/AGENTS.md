# emsr906-natural-land-use: agent guide

EMSR906, Wildfires in Province of Leon, Spain (Spain), activated 2026-07-27. AOIs: 01 Castropodame, 02 Murias-de-Ponjos.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR906_AOI01_GRA_PRODUCT_v1.zip`, `EMSR906_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 2,242
- `product_type`: `GRA` 2,242
- `notation`: `Not Applicable` 2,242
- `det_method`: `Automatic extraction` 2,242
- `damage_gra`: `Affected` 2,242
- `obj_type`: `3-Forests and Semi-natural Areas` 2,169; `2-Agricultural Areas` 73
- `info`: `311-Broad-leaved forest` 991; `322-Moors and heathland` 422; `313-Mixed forest` 417; `324-Transitional woodland shrub` 184; `312-Coniferous forest` 104; `231-Pastures` 62; `321-Natural grassland` 43; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 11; `333-Sparsely vegetated areas` 8
- `dmg_src_name`: `Legion` 1,855; `SPOT-6-7` 387
- `or_src_name`: `CLC` 2,242

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr906/emsr906-natural-land-use/emsr906-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR906](../README.md).
- AOI outlines: `aoi_number` joins [emsr906-analysis-extent](../emsr906-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
