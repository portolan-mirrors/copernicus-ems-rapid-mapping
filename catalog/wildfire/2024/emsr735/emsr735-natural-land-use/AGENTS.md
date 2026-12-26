# emsr735-natural-land-use: agent guide

EMSR735, Wildfire in Kos, Greece (Greece), activated 2024-07-02. AOIs: 01 Kos.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR735_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 230
- `product_type`: `GRA` 230
- `notation`: `Not Applicable` 230
- `det_method`: `Automatic extraction` 230
- `damage_gra`: `Affected` 230
- `obj_type`: `2-Agricultural Areas` 161; `3-Forests and Semi-natural Areas` 69
- `info`: `223-Olive groves` 85; `211-Non-irrigated arable land` 76; `323-Sclerophyllous vegetation` 35; `321-Natural grassland` 34
- `dmg_src_name`: `GeoEye-1` 230
- `or_src_name`: `CLC` 230

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr735/emsr735-natural-land-use/emsr735-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR735](../README.md).
- AOI outlines: `aoi_number` joins [emsr735-analysis-extent](../emsr735-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
