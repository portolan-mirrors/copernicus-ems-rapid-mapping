# emsr682-natural-land-use: agent guide

EMSR682, Wildfire in Portbou, Spain (Spain), activated 2023-08-05. AOIs: 01 Portbou.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR682_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 38
- `product_type`: `GRA` 38
- `notation`: `Not Applicable` 38
- `det_method`: `Automatic extraction` 38
- `damage_gra`: `Affected` 38
- `obj_type`: `3-Forests and Semi-natural Areas` 18; `998-Other` 16; `2-Agricultural Areas` 4
- `info`: `998-Other` 16; `323-Sclerophyllous vegetation` 11; `312-Coniferous forest` 6; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 4; `332-Bare rock` 1
- `dmg_src_name`: `Pleiades-1A-1B` 38
- `or_src_name`: `CLC` 38

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr682/emsr682-natural-land-use/emsr682-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR682](../README.md).
- AOI outlines: `aoi_number` joins [emsr682-analysis-extent](../emsr682-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
