# emsr743-natural-land-use: agent guide

EMSR743, Wildfire in Central Greece, Greece (Greece), activated 2024-07-30. AOIs: 01 Petries.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR743_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 38
- `product_type`: `GRA` 38
- `notation`: `Not Applicable` 38
- `det_method`: `Automatic extraction` 38
- `damage_gra`: `Affected` 38
- `obj_type`: `2-Agricultural Areas` 32; `3-Forests and Semi-natural Areas` 6
- `info`: `242-Complex cultivation patterns` 17; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 9; `212-Permanently irrigated land` 6; `323-Sclerophyllous vegetation` 6
- `dmg_src_name`: `GeoEye-1` 38
- `or_src_name`: `CLC` 38

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr743/emsr743-natural-land-use/emsr743-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR743](../README.md).
- AOI outlines: `aoi_number` joins [emsr743-analysis-extent](../emsr743-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
