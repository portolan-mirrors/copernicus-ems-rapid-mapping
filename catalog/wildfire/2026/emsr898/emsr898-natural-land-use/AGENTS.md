# emsr898-natural-land-use: agent guide

EMSR898, Wildfire in La Mierla, Spain (Spain), activated 2026-07-20. AOIs: 01 La Mierla, 02 Selas.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR898_AOI01_GRA_PRODUCT_v1.zip`, `EMSR898_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 30,581
- `product_type`: `GRA` 30,581
- `notation`: `Not Applicable` 30,581
- `det_method`: `Automatic extraction` 30,581
- `damage_gra`: `Affected` 30,581
- `obj_type`: `3-Forests and Semi-natural Areas` 27,366; `2-Agricultural Areas` 2,806; `998-Other` 409
- `info`: `312-Coniferous forest` 12,120; `323-Sclerophyllous vegetation` 4,507; `321-Natural grassland` 4,342; `313-Mixed forest` 2,296; `211-Non-irrigated arable land` 2,044; `311-Broad-leaved forest` 2,027; `324-Transitional woodland shrub` 1,184; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 585; `333-Sparsely vegetated areas` 549; `998-Other` 409; `332-Bare rock` 212; `331-Beaches, dunes, and sand plains` 129; `212-Permanently irrigated land` 105; `231-Pastures` 69; `242-Complex cultivation patterns` 3
- `dmg_src_name`: `Legion` 30,581
- `or_src_name`: `CLC` 30,581

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr898/emsr898-natural-land-use/emsr898-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR898](../README.md).
- AOI outlines: `aoi_number` joins [emsr898-analysis-extent](../emsr898-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
