# emsr883-natural-land-use: agent guide

EMSR883, Wildfire in Greenland (Greenland, Denmark), activated 2026-06-16. AOIs: 01 Sisimiut.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR883_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 1
- `product_type`: `GRA` 1
- `notation`: `Not Applicable` 1
- `det_method`: `Automatic extraction` 1
- `damage_gra`: `Affected` 1
- `obj_type`: `3-Forests and Semi-natural Areas` 1
- `info`: `333-Sparsely vegetated areas` 1
- `dmg_src_name`: `Sentinel-2` 1
- `or_src_name`: `GlobeLand30` 1

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr883/emsr883-natural-land-use/emsr883-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR883](../README.md).
- AOI outlines: `aoi_number` joins [emsr883-analysis-extent](../emsr883-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
