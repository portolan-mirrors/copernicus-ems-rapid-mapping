# emsr819-analysis-extent: agent guide

EMSR819, Wildfire in Evia Island, Greece (Greece), activated 2025-07-26. AOIs: 01 Pissonas.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR819_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 5; `areaOfInterestA` 1
- `product_type`: `DEL` 6
- `obj_type`: `Not Analysed - No data` 3; `Image Footprint` 2; `<null>` 1
- `or_src_name`: `WorldView-2` 4; `<null>` 1; `Sentinel-2` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr819/emsr819-analysis-extent/emsr819-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR819](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR819' selects this activation's. Not in it: `imageFootprintA`.
