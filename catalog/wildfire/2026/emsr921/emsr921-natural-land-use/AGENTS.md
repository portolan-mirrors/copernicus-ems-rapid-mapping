# emsr921-natural-land-use: agent guide

EMSR921, Wildfire in Aragon, Spain (Spain), activated 2026-08-15. AOIs: 01 Santa Cruz del la Seros.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR921_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 5,891
- `product_type`: `GRA` 5,891
- `notation`: `Not Applicable` 5,891
- `det_method`: `Automatic extraction` 5,891
- `damage_gra`: `Affected` 5,891
- `obj_type`: `3-Forests and Semi-natural Areas` 4,481; `2-Agricultural Areas` 1,402; `998-Other` 8
- `info`: `312-Coniferous forest` 1,346; `313-Mixed forest` 1,337; `211-Non-irrigated arable land` 1,056; `323-Sclerophyllous vegetation` 688; `322-Moors and heathland` 431; `324-Transitional woodland shrub` 334; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 329; `311-Broad-leaved forest` 196; `333-Sparsely vegetated areas` 96; `321-Natural grassland` 53; `242-Complex cultivation patterns` 17; `998-Other` 8
- `dmg_src_name`: `SPOT-6-7` 5,891
- `or_src_name`: `CLC` 5,891

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr921/emsr921-natural-land-use/emsr921-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR921](../README.md).
- AOI outlines: `aoi_number` joins [emsr921-analysis-extent](../emsr921-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
