# emsr826-natural-land-use: agent guide

EMSR826, Wildfire in Spain (Spain), activated 2025-08-08. AOIs: 01 El Arenal.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR826_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 1,190
- `product_type`: `GRA` 1,190
- `notation`: `Not Applicable` 1,190
- `det_method`: `Automatic extraction` 1,190
- `damage_gra`: `Affected` 1,190
- `obj_type`: `3-Forests and Semi-natural Areas` 984; `2-Agricultural Areas` 206
- `info`: `312-Coniferous forest` 288; `313-Mixed forest` 261; `324-Transitional woodland shrub` 230; `323-Sclerophyllous vegetation` 140; `222-Fruit trees and berry plantations` 111; `223-Olive groves` 75; `321-Natural grassland` 49; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 20; `333-Sparsely vegetated areas` 9; `311-Broad-leaved forest` 7
- `dmg_src_name`: `Pleiades-1A-1B` 1,190
- `or_src_name`: `CLC` 1,190

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr826/emsr826-natural-land-use/emsr826-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR826](../README.md).
- AOI outlines: `aoi_number` joins [emsr826-analysis-extent](../emsr826-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
