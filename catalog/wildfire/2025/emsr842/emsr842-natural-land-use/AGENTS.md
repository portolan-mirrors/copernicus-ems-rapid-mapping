# emsr842-natural-land-use: agent guide

EMSR842, Wildfire in Spain and Portugal (Spain), activated 2025-09-19. AOIs: 01 Zamora, 02 Pendilla de Arbas.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR842_AOI01_GRA_PRODUCT_v1.zip`, `EMSR842_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 397
- `product_type`: `GRA` 397
- `notation`: `Not Applicable` 397
- `det_method`: `Automatic extraction` 397
- `damage_gra`: `Affected` 397
- `obj_type`: `2-Agricultural Areas` 263; `3-Forests and Semi-natural Areas` 134
- `info`: `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 204; `322-Moors and heathland` 134; `231-Pastures` 59
- `dmg_src_name`: `GeoSat-2` 348; `Pleiades-1A-1B` 49
- `or_src_name`: `CLC` 397

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr842/emsr842-natural-land-use/emsr842-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR842](../README.md).
- AOI outlines: `aoi_number` joins [emsr842-analysis-extent](../emsr842-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
