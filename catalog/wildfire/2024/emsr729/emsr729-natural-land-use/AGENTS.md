# emsr729-natural-land-use: agent guide

EMSR729, Wildfire in Greece (Greece), activated 2024-06-19. AOIs: 01 Koropi.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR729_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 34
- `product_type`: `GRA` 34
- `notation`: `Not Applicable` 34
- `det_method`: `Automatic extraction` 34
- `damage_gra`: `Affected` 34
- `obj_type`: `998-Other` 25; `2-Agricultural Areas` 8; `3-Forests and Semi-natural Areas` 1
- `info`: `998-Other` 25; `242-Complex cultivation patterns` 8; `323-Sclerophyllous vegetation` 1
- `dmg_src_name`: `WorldView-3` 34
- `or_src_name`: `CLC` 34

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr729/emsr729-natural-land-use/emsr729-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR729](../README.md).
- AOI outlines: `aoi_number` joins [emsr729-analysis-extent](../emsr729-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
