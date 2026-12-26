# emsr839-hydrography: agent guide

EMSR839, Earthquake in Afghanistan (Afghanistan), activated 2025-09-01. AOIs: 01 Dona'i, 02 Babur, 05 Kuz Kunar, 06 Nakamora Park, 07 Bamba Kot, 08 Daruntah Dam, 09 Garangal, 10 Asadabad, 11 Chapa Dara, 12 Surdan park.

Layers `hydrographyL`, `hydrographyA` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR839_AOI01_REF_PRODUCT_v1.zip`, `EMSR839_AOI02_REF_PRODUCT_v1.zip`, `EMSR839_AOI05_REF_PRODUCT_v1.zip`, `EMSR839_AOI06_REF_PRODUCT_v1.zip`, `EMSR839_AOI07_REF_PRODUCT_v1.zip`, `EMSR839_AOI08_REF_PRODUCT_v1.zip`, `EMSR839_AOI09_REF_PRODUCT_v1.zip`, `EMSR839_AOI10_REF_PRODUCT_v2.zip`, `EMSR839_AOI11_REF_PRODUCT_v2.zip`, `EMSR839_AOI12_REF_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `hydrographyL` 536; `hydrographyA` 66
- `product_type`: `REF` 602
- `notation`: `Not Applicable` 602
- `obj_type`: `BH141-Stream` 362; `BH140-River` 189; `BH130-Reservoir` 43; `BH080-Lake` 8
- `or_src_name`: `ESRI World Imagery` 253; `Open Street Map` 184; `WorldView-2` 87; `WorldView-3` 46; `Legion` 32

`source_layer` = `hydrographyL` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr839/emsr839-hydrography/emsr839-hydrography.parquet')
WHERE "source_layer" = 'hydrographyL'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR839](../README.md).
- AOI outlines: `aoi_number` joins [emsr839-analysis-extent](../emsr839-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
