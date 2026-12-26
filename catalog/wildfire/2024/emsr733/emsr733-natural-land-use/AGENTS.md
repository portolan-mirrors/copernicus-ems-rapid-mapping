# emsr733-natural-land-use: agent guide

EMSR733, Wildfire in Attica, Greece (Greece), activated 2024-07-01. AOIs: 01 Katsimidhi, 02 Stamata, 03 Keratea.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR733_AOI01_GRA_PRODUCT_v1.zip`, `EMSR733_AOI02_GRA_PRODUCT_v1.zip`, `EMSR733_AOI03_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 97
- `product_type`: `GRA` 97
- `notation`: `Not Applicable` 97
- `det_method`: `Automatic extraction` 97
- `damage_gra`: `Affected` 97
- `obj_type`: `2-Agricultural Areas` 50; `3-Forests and Semi-natural Areas` 37; `998-Other` 10
- `info`: `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 30; `242-Complex cultivation patterns` 20; `312-Coniferous forest` 12; `324-Transitional woodland shrub` 10; `998-Other` 10; `323-Sclerophyllous vegetation` 7; `313-Mixed forest` 5; `321-Natural grassland` 3
- `dmg_src_name`: `WorldView-3` 97
- `or_src_name`: `CLC` 97

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr733/emsr733-natural-land-use/emsr733-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR733](../README.md).
- AOI outlines: `aoi_number` joins [emsr733-analysis-extent](../emsr733-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
