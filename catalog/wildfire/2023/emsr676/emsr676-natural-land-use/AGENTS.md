# emsr676-natural-land-use: agent guide

EMSR676, Wildfire in Aigio, Peloponnese, Greece (Greece), activated 2023-07-24. AOIs: 01 Aigio.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR676_AOI01_GRA_MONIT01_v1.zip`, `EMSR676_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 144
- `product_type`: `GRA` 144
- `notation`: `Not Applicable` 144
- `det_method`: `Automatic extraction` 144
- `damage_gra`: `Affected` 144
- `obj_type`: `2-Agricultural Areas` 101; `3-Forests and Semi-natural Areas` 35; `998-Other` 8
- `info`: `223-Olive groves` 27; `324-Transitional woodland shrub` 23; `222-Fruit trees and berry plantations` 20; `242-Complex cultivation patterns` 20; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 18; `221-Vineyards` 16; `998-Other` 8; `323-Sclerophyllous vegetation` 8; `331-Beaches, dunes, and sand plains` 2; `333-Sparsely vegetated areas` 2
- `dmg_src_name`: `Pleiades-1A-1B` 88; `SPOT-6-7` 56
- `or_src_name`: `CLC` 144

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr676/emsr676-natural-land-use/emsr676-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR676](../README.md).
- AOI outlines: `aoi_number` joins [emsr676-analysis-extent](../emsr676-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
