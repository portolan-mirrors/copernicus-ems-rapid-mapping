# emsr751-natural-land-use: agent guide

EMSR751, Mass movement in Campania Region, Italy (Italy), activated 2024-09-01. AOIs: 01 San Felice a Cancello.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR751_AOI01_REF_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 10
- `product_type`: `REF` 10
- `notation`: `Not Applicable` 10
- `det_method`: `Not Applicable` 10
- `obj_type`: `2-Agricultural Areas` 5; `3-Forests and Semi-natural Areas` 4; `998-Other` 1
- `info`: `311-Broad-leaved forest` 2; `222-Fruit trees and berry plantations` 2; `242-Complex cultivation patterns` 1; `998-Other` 1; `223-Olive groves` 1; `324-Transitional woodland shrub` 1; `321-Natural grassland` 1; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 1
- `dmg_src_name`: `Not Applicable` 10
- `or_src_name`: `CLC` 10

Rows by layer and product:

```sql
SELECT source_layer, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/mass-movement/emsr751/emsr751-natural-land-use/emsr751-natural-land-use.parquet')
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR751](../README.md).
- AOI outlines: `aoi_number` joins [emsr751-analysis-extent](../emsr751-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
