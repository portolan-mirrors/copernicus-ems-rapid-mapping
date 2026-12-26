# emsr699-natural-land-use: agent guide

EMSR699, Industrial accident in Osijek, Croatia (Croatia), activated 2023-10-09. AOIs: 01 Brijest.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR699_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 3
- `product_type`: `GRA` 3
- `notation`: `Not Applicable` 3
- `det_method`: `Automatic extraction` 3
- `damage_gra`: `Affected` 3
- `obj_type`: `998-Other` 2; `2-Agricultural Areas` 1
- `info`: `998-Other` 2; `211-Non-irrigated arable land` 1
- `dmg_src_name`: `Pleiades Neo` 3
- `or_src_name`: `CLC` 3

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/industrial-accident/emsr699/emsr699-natural-land-use/emsr699-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR699](../README.md).
- AOI outlines: `aoi_number` joins [emsr699-analysis-extent](../emsr699-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
