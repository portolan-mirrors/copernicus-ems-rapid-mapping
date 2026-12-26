# emsr769-analysis-extent: agent guide

EMSR769, Wildfire in Geraki, Greece (Greece), activated 2024-10-04. AOIs: 01 Geraki.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR769_AOI01_GRA_MONIT01_v1.zip`, `EMSR769_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 210; `areaOfInterestA` 2
- `product_type`: `GRA` 212
- `obj_type`: `Not Analysed` 205; `Image Footprint` 4; `<null>` 2; `Not Analysed - No data` 1
- `or_src_name`: `Pleiades-1A-1B` 208; `<null>` 2; `Sentinel-2` 2

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr769/emsr769-analysis-extent/emsr769-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR769](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR769' selects this activation's. Not in it: `imageFootprintA`.
