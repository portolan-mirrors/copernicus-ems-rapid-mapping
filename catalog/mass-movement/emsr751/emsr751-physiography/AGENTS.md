# emsr751-physiography: agent guide

EMSR751, Mass movement in Campania Region, Italy (Italy), activated 2024-09-01. AOIs: 01 San Felice a Cancello.

Layers `physiographyL` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR751_AOI01_REF_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `physiographyL` 10
- `product_type`: `REF` 10
- `notation`: `Not Applicable` 10
- `obj_type`: `CA010-Elevation Contour` 10
- `or_src_name`: `SRTM` 10

`source_layer` = `physiographyL` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/mass-movement/emsr751/emsr751-physiography/emsr751-physiography.parquet')
WHERE "source_layer" = 'physiographyL'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR751](../README.md).
- AOI outlines: `aoi_number` joins [emsr751-analysis-extent](../emsr751-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
