# emsr822-natural-land-use: agent guide

EMSR822, Wildfire in Bulgaria and Republic of Serbia (Bulgaria), activated 2025-07-26. AOIs: 02 Strumiany.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR822_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 1,278
- `product_type`: `GRA` 1,278
- `notation`: `Not Applicable` 1,278
- `det_method`: `Automatic extraction` 1,278
- `damage_gra`: `Affected` 1,278
- `obj_type`: `3-Forests and Semi-natural Areas` 1,051; `2-Agricultural Areas` 227
- `info`: `313-Mixed forest` 431; `324-Transitional woodland shrub` 293; `312-Coniferous forest` 245; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 169; `321-Natural grassland` 69; `221-Vineyards` 43; `311-Broad-leaved forest` 13; `242-Complex cultivation patterns` 9; `211-Non-irrigated arable land` 3; `231-Pastures` 3
- `dmg_src_name`: `GeoEye-1` 1,278
- `or_src_name`: `CLC` 1,278

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr822/emsr822-natural-land-use/emsr822-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR822](../README.md).
- AOI outlines: `aoi_number` joins [emsr822-analysis-extent](../emsr822-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
