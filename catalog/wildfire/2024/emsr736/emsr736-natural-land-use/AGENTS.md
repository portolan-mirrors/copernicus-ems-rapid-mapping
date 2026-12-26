# emsr736-natural-land-use: agent guide

EMSR736, Wildfire in Gjirokastra and Vlora, Albania (Albania), activated 2024-07-10. AOIs: 01 Frashtan.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR736_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 317
- `product_type`: `GRA` 317
- `notation`: `Not Applicable` 317
- `det_method`: `Automatic extraction` 317
- `damage_gra`: `Affected` 317
- `obj_type`: `3-Forests and Semi-natural Areas` 294; `998-Other` 13; `2-Agricultural Areas` 10
- `info`: `324-Transitional woodland shrub` 117; `311-Broad-leaved forest` 58; `321-Natural grassland` 51; `333-Sparsely vegetated areas` 45; `323-Sclerophyllous vegetation` 23; `998-Other` 13; `211-Non-irrigated arable land` 8; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 2
- `dmg_src_name`: `SPOT-6-7` 317
- `or_src_name`: `CLC` 317

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr736/emsr736-natural-land-use/emsr736-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR736](../README.md).
- AOI outlines: `aoi_number` joins [emsr736-analysis-extent](../emsr736-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
