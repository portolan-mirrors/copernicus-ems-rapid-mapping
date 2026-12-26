# emsr730-analysis-extent: agent guide

EMSR730, Wildfire in Latas, Greece (Greece), activated 2024-06-22. AOIs: 01 Latas.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR730_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 3; `areaOfInterestA` 1
- `product_type`: `GRA` 4
- `obj_type`: `Image Footprint` 3; `<null>` 1
- `or_src_name`: `WorldView-2` 2; `Pleiades-1A-1B` 1; `<null>` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr730/emsr730-analysis-extent/emsr730-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR730](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR730' selects this activation's. Not in it: `imageFootprintA`.
