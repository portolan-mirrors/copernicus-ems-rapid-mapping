# emsr847-hydrography: agent guide

EMSR847, Tropical Cyclone Melissa in the Caribbean (Haiti, Cuba, Jamaica), activated 2025-10-26. AOIs: 01 Kingston, 02 Portmore, 03 Morant Bay, 04 Fairy Hills.

Layers `hydrographyA`, `hydrographyL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR847_AOI01_REF_PRODUCT_v1.zip`, `EMSR847_AOI02_REF_PRODUCT_v1.zip`, `EMSR847_AOI03_REF_PRODUCT_v1.zip`, `EMSR847_AOI04_REF_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `hydrographyA` 112; `hydrographyL` 95
- `product_type`: `REF` 207
- `notation`: `Not Applicable` 207
- `obj_type`: `BH140-River` 93; `BH141-Stream` 69; `BH080-Lake` 42; `BH130-Reservoir` 3
- `or_src_name`: `Open Street Map` 177; `ESRI World Imagery` 25; `GeoEye-1` 5

`source_layer` = `hydrographyA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2025/emsr847/emsr847-hydrography/emsr847-hydrography.parquet')
WHERE "source_layer" = 'hydrographyA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR847](../README.md).
- AOI outlines: `aoi_number` joins [emsr847-analysis-extent](../emsr847-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
