# emsr839-natural-land-use: agent guide

EMSR839, Earthquake in Afghanistan (Afghanistan), activated 2025-09-01. AOIs: 01 Dona'i, 02 Babur, 05 Kuz Kunar, 06 Nakamora Park, 07 Bamba Kot, 08 Daruntah Dam, 09 Garangal, 10 Asadabad, 11 Chapa Dara, 12 Surdan park.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR839_AOI01_REF_PRODUCT_v1.zip`, `EMSR839_AOI02_REF_PRODUCT_v1.zip`, `EMSR839_AOI05_REF_PRODUCT_v1.zip`, `EMSR839_AOI06_REF_PRODUCT_v1.zip`, `EMSR839_AOI07_REF_PRODUCT_v1.zip`, `EMSR839_AOI08_REF_PRODUCT_v1.zip`, `EMSR839_AOI09_REF_PRODUCT_v1.zip`, `EMSR839_AOI10_REF_PRODUCT_v2.zip`, `EMSR839_AOI11_REF_PRODUCT_v2.zip`, `EMSR839_AOI12_REF_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 9,557
- `product_type`: `REF` 9,557
- `notation`: `Not Applicable` 9,557
- `det_method`: `Not Applicable` 9,557
- `obj_type`: `3-Forests and Semi-natural Areas` 8,449; `998-Other` 730; `2-Agricultural Areas` 268; `4-Wetlands` 110
- `info`: `32-Shrub and/or herbaceous vegetation association` 2,174; `31-Forests` 1,983; `33-Open spaces with little or no vegetation` 1,846; `321-Natural grassland` 1,519; `998-Other` 730; `312-Coniferous forest` 436; `333-Sparsely vegetated areas` 285; `24-Heterogeneous agricultural areas` 268; `323-Sclerophyllous vegetation` 206; `411-Inland marshes` 110
- `dmg_src_name`: `Not Applicable` 9,557
- `or_src_name`: `GlobeLand30` 4,979; `Copernicus Global Land Cover` 4,578

Rows by layer and product:

```sql
SELECT source_layer, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr839/emsr839-natural-land-use/emsr839-natural-land-use.parquet')
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR839](../README.md).
- AOI outlines: `aoi_number` joins [emsr839-analysis-extent](../emsr839-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
