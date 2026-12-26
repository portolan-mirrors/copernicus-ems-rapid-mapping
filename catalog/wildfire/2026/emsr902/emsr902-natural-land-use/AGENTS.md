# emsr902-natural-land-use: agent guide

EMSR902, Wildfire in Biscarrosse, France (France), activated 2026-07-24. AOIs: 01 Biscarrosse.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR902_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 4,091
- `product_type`: `GRA` 4,091
- `notation`: `Not Applicable` 4,091
- `det_method`: `Automatic extraction` 4,091
- `damage_gra`: `Affected` 4,091
- `obj_type`: `3-Forests and Semi-natural Areas` 2,967; `998-Other` 935; `2-Agricultural Areas` 149; `4-Wetlands` 40
- `info`: `312-Coniferous forest` 1,241; `324-Transitional woodland shrub` 1,116; `998-Other` 935; `313-Mixed forest` 454; `311-Broad-leaved forest` 156; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 141; `411-Inland marshes` 40; `231-Pastures` 8
- `dmg_src_name`: `Legion` 4,091
- `or_src_name`: `CLC` 4,091

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr902/emsr902-natural-land-use/emsr902-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR902](../README.md).
- AOI outlines: `aoi_number` joins [emsr902-analysis-extent](../emsr902-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
