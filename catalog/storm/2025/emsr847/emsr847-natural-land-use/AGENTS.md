# emsr847-natural-land-use: agent guide

EMSR847, Tropical Cyclone Melissa in the Caribbean (Haiti, Cuba, Jamaica), activated 2025-10-26. AOIs: 01 Kingston, 02 Portmore, 03 Morant Bay, 04 Fairy Hills.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR847_AOI01_REF_PRODUCT_v1.zip`, `EMSR847_AOI02_REF_PRODUCT_v1.zip`, `EMSR847_AOI03_REF_PRODUCT_v1.zip`, `EMSR847_AOI04_REF_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 3,770
- `product_type`: `REF` 3,770
- `notation`: `Not Applicable` 3,770
- `det_method`: `Not Applicable` 3,770
- `obj_type`: `3-Forests and Semi-natural Areas` 2,990; `998-Other` 387; `2-Agricultural Areas` 206; `4-Wetlands` 187
- `info`: `32-Shrub and/or herbaceous vegetation association` 1,268; `31-Forests` 1,030; `311-Broad-leaved forest` 681; `998-Other` 387; `24-Heterogeneous agricultural areas` 206; `411-Inland marshes` 187; `333-Sparsely vegetated areas` 11
- `dmg_src_name`: `Not Applicable` 3,770
- `or_src_name`: `Copernicus Global Land Cover` 3,770

Rows by layer and product:

```sql
SELECT source_layer, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2025/emsr847/emsr847-natural-land-use/emsr847-natural-land-use.parquet')
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR847](../README.md).
- AOI outlines: `aoi_number` joins [emsr847-analysis-extent](../emsr847-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
