# emsr807-analysis-extent: agent guide

EMSR807, Wildfire in Greece (Greece), activated 2025-06-26. AOIs: 01 Thymari.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR807_AOI01_GRA_MONIT01_v2.zip`, `EMSR807_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 4; `areaOfInterestA` 2
- `product_type`: `GRA` 6
- `obj_type`: `Image Footprint` 4; `<null>` 2
- `or_src_name`: `<null>` 2; `WorldView-3` 2; `GeoEye-1` 1; `SPOT-6-7` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr807/emsr807-analysis-extent/emsr807-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR807](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR807' selects this activation's. Not in it: `imageFootprintA`.
