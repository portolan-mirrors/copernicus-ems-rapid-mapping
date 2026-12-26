# emsr678-natural-land-use: agent guide

EMSR678, Wildfire in Euboea Prefecture, Greece (Greece), activated 2023-07-24. AOIs: 01 Karistos.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR678_AOI01_GRA_MONIT01_v1.zip`, `EMSR678_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 116
- `product_type`: `GRA` 116
- `notation`: `Not Applicable` 116
- `det_method`: `Automatic extraction` 116
- `damage_gra`: `Affected` 116
- `obj_type`: `3-Forests and Semi-natural Areas` 77; `2-Agricultural Areas` 23; `998-Other` 16
- `info`: `321-Natural grassland` 26; `323-Sclerophyllous vegetation` 22; `333-Sparsely vegetated areas` 18; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 17; `998-Other` 16; `324-Transitional woodland shrub` 9; `231-Pastures` 6; `311-Broad-leaved forest` 2
- `dmg_src_name`: `Pleiades-1A-1B` 116
- `or_src_name`: `CLC` 116

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr678/emsr678-natural-land-use/emsr678-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR678](../README.md).
- AOI outlines: `aoi_number` joins [emsr678-analysis-extent](../emsr678-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
