# emsr885-natural-land-use: agent guide

EMSR885, Wildfire in Aragon, Spain (Spain), activated 2026-06-25. AOIs: 01 San Esteban de Litera.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR885_AOI01_GRA_PRODUCT_v3.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 3,901
- `product_type`: `GRA` 3,901
- `notation`: `Not Applicable` 3,901
- `det_method`: `Automatic extraction` 3,901
- `damage_gra`: `Affected` 3,901
- `obj_type`: `2-Agricultural Areas` 3,014; `3-Forests and Semi-natural Areas` 887
- `info`: `211-Non-irrigated arable land` 2,179; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 601; `311-Broad-leaved forest` 257; `313-Mixed forest` 244; `242-Complex cultivation patterns` 207; `324-Transitional woodland shrub` 149; `312-Coniferous forest` 148; `323-Sclerophyllous vegetation` 89; `223-Olive groves` 27
- `dmg_src_name`: `Legion` 3,901
- `or_src_name`: `CLC` 3,901

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr885/emsr885-natural-land-use/emsr885-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR885](../README.md).
- AOI outlines: `aoi_number` joins [emsr885-analysis-extent](../emsr885-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
