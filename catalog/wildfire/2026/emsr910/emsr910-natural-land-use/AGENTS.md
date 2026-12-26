# emsr910-natural-land-use: agent guide

EMSR910, Wildfire in Achaia, Greece (Greece), activated 2026-08-01. AOIs: 01 Kamares.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR910_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 231
- `product_type`: `GRA` 231
- `notation`: `Not Applicable` 231
- `det_method`: `Automatic extraction` 231
- `damage_gra`: `Affected` 231
- `obj_type`: `2-Agricultural Areas` 166; `3-Forests and Semi-natural Areas` 65
- `info`: `221-Vineyards` 100; `323-Sclerophyllous vegetation` 40; `223-Olive groves` 39; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 20; `331-Beaches, dunes, and sand plains` 16; `311-Broad-leaved forest` 9; `242-Complex cultivation patterns` 7
- `dmg_src_name`: `Legion` 231
- `or_src_name`: `CLC` 231

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr910/emsr910-natural-land-use/emsr910-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR910](../README.md).
- AOI outlines: `aoi_number` joins [emsr910-analysis-extent](../emsr910-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
