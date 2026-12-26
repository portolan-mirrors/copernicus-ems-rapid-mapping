# emsr890-natural-land-use: agent guide

EMSR890, Wildfire in Diois, France (France), activated 2026-07-07. AOIs: 01 Die.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR890_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 1,924
- `product_type`: `GRA` 1,924
- `notation`: `Not Applicable` 1,924
- `det_method`: `Automatic extraction` 1,924
- `damage_gra`: `Affected` 1,924
- `obj_type`: `3-Forests and Semi-natural Areas` 1,626; `2-Agricultural Areas` 298
- `info`: `312-Coniferous forest` 653; `313-Mixed forest` 316; `324-Transitional woodland shrub` 267; `311-Broad-leaved forest` 138; `231-Pastures` 103; `323-Sclerophyllous vegetation` 97; `242-Complex cultivation patterns` 81; `211-Non-irrigated arable land` 76; `332-Bare rock` 56; `321-Natural grassland` 50; `333-Sparsely vegetated areas` 49; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 28; `221-Vineyards` 10
- `dmg_src_name`: `Legion` 1,924
- `or_src_name`: `CLC` 1,924

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr890/emsr890-natural-land-use/emsr890-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR890](../README.md).
- AOI outlines: `aoi_number` joins [emsr890-analysis-extent](../emsr890-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
