# emsr900-natural-land-use: agent guide

EMSR900, Wildfire in Central Spain (Spain), activated 2026-07-23. AOIs: 01 Brieva, 02 Villa del Prado, 04 Piedralaves, 05 San Martin de Valdeiglesias, 06 Navas del Rey, 07 La Rinconada.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR900_AOI01_GRA_PRODUCT_v1.zip`, `EMSR900_AOI02_GRA_PRODUCT_v1.zip`, `EMSR900_AOI04_GRA_MONIT01_v1.zip`, `EMSR900_AOI04_GRA_PRODUCT_v1.zip`, `EMSR900_AOI05_GRA_MONIT01_v1.zip`, `EMSR900_AOI05_GRA_PRODUCT_v1.zip`, `EMSR900_AOI06_GRA_PRODUCT_v1.zip`, `EMSR900_AOI07_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 51,984
- `product_type`: `GRA` 51,984
- `notation`: `Not Applicable` 51,984
- `det_method`: `Automatic extraction` 51,984
- `damage_gra`: `Affected` 51,984
- `obj_type`: `3-Forests and Semi-natural Areas` 34,637; `2-Agricultural Areas` 12,591; `998-Other` 4,756
- `info`: `313-Mixed forest` 11,951; `312-Coniferous forest` 6,668; `311-Broad-leaved forest` 5,594; `998-Other` 4,756; `231-Pastures` 4,285; `321-Natural grassland` 4,178; `221-Vineyards` 3,645; `323-Sclerophyllous vegetation` 3,122; `324-Transitional woodland shrub` 2,981; `242-Complex cultivation patterns` 2,464; `223-Olive groves` 649; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 563; `211-Non-irrigated arable land` 504; `244-Agro-forestry areas` 473; `333-Sparsely vegetated areas` 134; `332-Bare rock` 8; `241-Annual crops associated with permanent crops` 8; `334-Burnt areas` 1
- `dmg_src_name`: `Legion` 47,389; `Pleiades-1A-1B` 4,595
- `or_src_name`: `CLC` 51,984

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr900/emsr900-natural-land-use/emsr900-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR900](../README.md).
- AOI outlines: `aoi_number` joins [emsr900-analysis-extent](../emsr900-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
