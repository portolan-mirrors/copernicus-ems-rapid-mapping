# emsr848-hydrography: agent guide

EMSR848, Flood in central Viet Nam (Viet Nam), activated 2025-10-30. AOIs: 05 West Hue, 06 East Hue.

Layers `hydrographyA`, `hydrographyL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR848_AOI05_REF_PRODUCT_v1.zip`, `EMSR848_AOI06_REF_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `hydrographyA` 457; `hydrographyL` 401
- `product_type`: `REF` 858
- `notation`: `Not Applicable` 858
- `obj_type`: `BH141-Stream` 316; `BH140-River` 285; `BH130-Reservoir` 158; `BH080-Lake` 99
- `or_src_name`: `Open Street Map` 600; `SPOT-6-7` 258

`source_layer` = `hydrographyA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr848/emsr848-hydrography/emsr848-hydrography.parquet')
WHERE "source_layer" = 'hydrographyA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR848](../README.md).
- AOI outlines: `aoi_number` joins [emsr848-analysis-extent](../emsr848-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
