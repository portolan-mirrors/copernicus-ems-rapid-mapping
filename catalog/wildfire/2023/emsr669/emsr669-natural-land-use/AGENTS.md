# emsr669-natural-land-use: agent guide

EMSR669, Wildfire in Germany (Germany), activated 2023-06-12. AOIs: 01 Vielank.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR669_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 1
- `product_type`: `GRA` 1
- `notation`: `Not Applicable` 1
- `det_method`: `Automatic extraction` 1
- `damage_gra`: `Affected` 1
- `obj_type`: `3-Forests and Semi-natural Areas` 1
- `info`: `312-Coniferous forest` 1
- `dmg_src_name`: `Pleiades-1A-1B` 1
- `or_src_name`: `CLC` 1

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr669/emsr669-natural-land-use/emsr669-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR669](../README.md).
- AOI outlines: `aoi_number` joins [emsr669-analysis-extent](../emsr669-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
