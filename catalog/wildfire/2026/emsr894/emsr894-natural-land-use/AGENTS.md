# emsr894-natural-land-use: agent guide

EMSR894, Wildfire in Fontainebleau, France (France), activated 2026-07-13. AOIs: 01 Fontainebleau.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR894_AOI01_GRA_MONIT01_v1.zip`, `EMSR894_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 343
- `product_type`: `GRA` 343
- `notation`: `Not Applicable` 343
- `det_method`: `Automatic extraction` 343
- `damage_gra`: `Affected` 343
- `obj_type`: `3-Forests and Semi-natural Areas` 337; `998-Other` 6
- `info`: `312-Coniferous forest` 182; `311-Broad-leaved forest` 111; `313-Mixed forest` 36; `324-Transitional woodland shrub` 8; `998-Other` 6
- `dmg_src_name`: `Legion` 343
- `or_src_name`: `CLC` 343

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr894/emsr894-natural-land-use/emsr894-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR894](../README.md).
- AOI outlines: `aoi_number` joins [emsr894-analysis-extent](../emsr894-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
