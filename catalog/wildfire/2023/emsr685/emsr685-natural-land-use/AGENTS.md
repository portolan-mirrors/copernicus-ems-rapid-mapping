# emsr685-natural-land-use: agent guide

EMSR685, Fire in Tenerife, Spain (Spain), activated 2023-08-16. AOIs: 01 Candelaria.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR685_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 354
- `product_type`: `GRA` 354
- `notation`: `Not Applicable` 354
- `det_method`: `Automatic extraction` 354
- `damage_gra`: `Affected` 354
- `obj_type`: `3-Forests and Semi-natural Areas` 260; `2-Agricultural Areas` 70; `998-Other` 24
- `info`: `333-Sparsely vegetated areas` 51; `322-Moors and heathland` 48; `311-Broad-leaved forest` 48; `312-Coniferous forest` 43; `332-Bare rock` 33; `212-Permanently irrigated land` 25; `998-Other` 24; `324-Transitional woodland shrub` 22; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 18; `221-Vineyards` 13; `313-Mixed forest` 12; `222-Fruit trees and berry plantations` 8; `211-Non-irrigated arable land` 6; `323-Sclerophyllous vegetation` 2; `334-Burnt areas` 1
- `dmg_src_name`: `GeoEye-1` 283; `WorldView-3` 71
- `or_src_name`: `CLC` 354

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr685/emsr685-natural-land-use/emsr685-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR685](../README.md).
- AOI outlines: `aoi_number` joins [emsr685-analysis-extent](../emsr685-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
