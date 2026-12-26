# emsr892-natural-land-use: agent guide

EMSR892, Wildfire in Andalusia, Spain (Spain), activated 2026-07-10. AOIs: 01 Los Gallardos.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR892_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 4,462
- `product_type`: `GRA` 4,462
- `notation`: `Not Applicable` 4,462
- `det_method`: `Automatic extraction` 4,462
- `damage_gra`: `Affected` 4,462
- `obj_type`: `3-Forests and Semi-natural Areas` 3,066; `2-Agricultural Areas` 1,364; `998-Other` 32
- `info`: `323-Sclerophyllous vegetation` 2,018; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 758; `321-Natural grassland` 722; `242-Complex cultivation patterns` 268; `333-Sparsely vegetated areas` 259; `222-Fruit trees and berry plantations` 135; `231-Pastures` 102; `244-Agro-forestry areas` 94; `998-Other` 32; `324-Transitional woodland shrub` 29; `331-Beaches, dunes, and sand plains` 28; `312-Coniferous forest` 10; `212-Permanently irrigated land` 6; `211-Non-irrigated arable land` 1
- `dmg_src_name`: `Legion` 4,462
- `or_src_name`: `CLC` 4,462

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr892/emsr892-natural-land-use/emsr892-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR892](../README.md).
- AOI outlines: `aoi_number` joins [emsr892-analysis-extent](../emsr892-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
