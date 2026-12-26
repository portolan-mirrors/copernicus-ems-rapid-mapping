# emsr839-physiography: agent guide

EMSR839, Earthquake in Afghanistan (Afghanistan), activated 2025-09-01. AOIs: 01 Dona'i, 02 Babur, 05 Kuz Kunar, 06 Nakamora Park, 07 Bamba Kot, 08 Daruntah Dam, 09 Garangal, 10 Asadabad, 11 Chapa Dara, 12 Surdan park.

Layers `physiographyL` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR839_AOI01_REF_PRODUCT_v1.zip`, `EMSR839_AOI02_REF_PRODUCT_v1.zip`, `EMSR839_AOI05_REF_PRODUCT_v1.zip`, `EMSR839_AOI06_REF_PRODUCT_v1.zip`, `EMSR839_AOI07_REF_PRODUCT_v1.zip`, `EMSR839_AOI08_REF_PRODUCT_v1.zip`, `EMSR839_AOI09_REF_PRODUCT_v1.zip`, `EMSR839_AOI10_REF_PRODUCT_v2.zip`, `EMSR839_AOI11_REF_PRODUCT_v2.zip`, `EMSR839_AOI12_REF_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `physiographyL` 1,392
- `product_type`: `REF` 1,392
- `notation`: `Not Applicable` 1,392
- `obj_type`: `CA010-Elevation Contour` 1,392
- `or_src_name`: `FABDEM` 1,392

`source_layer` = `physiographyL` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr839/emsr839-physiography/emsr839-physiography.parquet')
WHERE "source_layer" = 'physiographyL'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR839](../README.md).
- AOI outlines: `aoi_number` joins [emsr839-analysis-extent](../emsr839-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
