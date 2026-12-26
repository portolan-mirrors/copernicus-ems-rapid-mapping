# emsr873-natural-land-use: agent guide

EMSR873, Wildfire in Tuscany, Italy (Italy), activated 2026-05-01. AOIs: 01 Pisa.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR873_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 678
- `product_type`: `GRA` 678
- `notation`: `Not Applicable` 678
- `det_method`: `Automatic extraction` 678
- `damage_gra`: `Affected` 678
- `obj_type`: `3-Forests and Semi-natural Areas` 493; `2-Agricultural Areas` 185
- `info`: `313-Mixed forest` 300; `312-Coniferous forest` 169; `223-Olive groves` 118; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 64; `324-Transitional woodland shrub` 24; `211-Non-irrigated arable land` 3
- `dmg_src_name`: `SPOT-6-7` 678
- `or_src_name`: `CLC` 678

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr873/emsr873-natural-land-use/emsr873-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR873](../README.md).
- AOI outlines: `aoi_number` joins [emsr873-analysis-extent](../emsr873-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
