# emsr917-natural-land-use: agent guide

EMSR917, Wildfire in Lura National Park, Albania (Albania), activated 2026-08-12. AOIs: 02 Kruje.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR917_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 282
- `product_type`: `GRA` 282
- `notation`: `Not Applicable` 282
- `det_method`: `Automatic extraction` 282
- `damage_gra`: `Affected` 282
- `obj_type`: `3-Forests and Semi-natural Areas` 204; `998-Other` 43; `2-Agricultural Areas` 35
- `info`: `321-Natural grassland` 83; `323-Sclerophyllous vegetation` 52; `998-Other` 43; `334-Burnt areas` 36; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 18; `311-Broad-leaved forest` 16; `242-Complex cultivation patterns` 9; `324-Transitional woodland shrub` 9; `312-Coniferous forest` 6; `223-Olive groves` 4; `231-Pastures` 3; `331-Beaches, dunes, and sand plains` 1; `222-Fruit trees and berry plantations` 1; `333-Sparsely vegetated areas` 1
- `dmg_src_name`: `Legion` 282
- `or_src_name`: `CLC` 282

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr917/emsr917-natural-land-use/emsr917-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR917](../README.md).
- AOI outlines: `aoi_number` joins [emsr917-analysis-extent](../emsr917-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
