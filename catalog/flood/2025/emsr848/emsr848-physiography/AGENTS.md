# emsr848-physiography: agent guide

EMSR848, Flood in central Viet Nam (Viet Nam), activated 2025-10-30. AOIs: 05 West Hue, 06 East Hue.

Layers `physiographyL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR848_AOI05_REF_PRODUCT_v1.zip`, `EMSR848_AOI06_REF_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `physiographyL` 1,166
- `product_type`: `REF` 1,166
- `notation`: `Not Applicable` 1,166
- `obj_type`: `CA010-Elevation Contour` 1,166
- `or_src_name`: `FABDEM` 1,166

`source_layer` = `physiographyL` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr848/emsr848-physiography/emsr848-physiography.parquet')
WHERE "source_layer" = 'physiographyL'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR848](../README.md).
- AOI outlines: `aoi_number` joins [emsr848-analysis-extent](../emsr848-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
