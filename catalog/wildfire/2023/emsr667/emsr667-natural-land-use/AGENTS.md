# emsr667-natural-land-use: agent guide

EMSR667, Wildfire in Caceres, Spain (Spain), activated 2023-05-19. AOIs: 01 Pinofranqueado.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR667_AOI01_GRA_PRODUCT_v3.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 6,848
- `product_type`: `GRA` 6,848
- `notation`: `Not Applicable` 6,848
- `det_method`: `Automatic extraction` 6,848
- `damage_gra`: `Moderate damage` 2,068; `High damage` 1,910; `Negligible to slight damage` 1,728; `Very high damage` 1,142
- `obj_type`: `3-Forests and Semi-natural Areas` 6,191; `2-Agricultural Areas` 657
- `info`: `323-Sclerophyllous vegetation` 2,281; `312-Coniferous forest` 1,901; `324-Transitional woodland shrub` 853; `322-Moors and heathland` 539; `333-Sparsely vegetated areas` 360; `321-Natural grassland` 215; `223-Olive groves` 195; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 183; `244-Agro-forestry areas` 95; `242-Complex cultivation patterns` 84; `313-Mixed forest` 40; `222-Fruit trees and berry plantations` 29; `221-Vineyards` 28; `212-Permanently irrigated land` 23; `211-Non-irrigated arable land` 20; `311-Broad-leaved forest` 2
- `dmg_src_name`: `SPOT-6-7` 6,848
- `or_src_name`: `CLC` 6,848

`damage_gra` = `Moderate damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr667/emsr667-natural-land-use/emsr667-natural-land-use.parquet')
WHERE "damage_gra" = 'Moderate damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR667](../README.md).
- AOI outlines: `aoi_number` joins [emsr667-analysis-extent](../emsr667-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
