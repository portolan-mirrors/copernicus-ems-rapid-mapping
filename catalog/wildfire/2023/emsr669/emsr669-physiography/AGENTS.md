# emsr669-physiography: agent guide

EMSR669, Wildfire in Germany (Germany), activated 2023-06-12. AOIs: 01 Vielank.

Layers `physiographyL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR669_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `physiographyL` 29
- `product_type`: `GRA` 29
- `notation`: `Not Applicable` 29
- `obj_type`: `CA010-Elevation Contour` 29
- `or_src_name`: `COP-DEM-EEA-10-R` 29

`source_layer` = `physiographyL` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr669/emsr669-physiography/emsr669-physiography.parquet')
WHERE "source_layer" = 'physiographyL'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR669](../README.md).
- AOI outlines: `aoi_number` joins [emsr669-analysis-extent](../emsr669-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
