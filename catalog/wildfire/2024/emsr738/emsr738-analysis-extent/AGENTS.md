# emsr738-analysis-extent: agent guide

EMSR738, Wildfire in Bulgaria (Bulgaria), activated 2024-07-18. AOIs: 01 Gorska Polyana.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR738_AOI01_DEL_MONIT01_v2.zip`, `EMSR738_AOI01_DEL_MONIT02_v2.zip`, `EMSR738_AOI01_DEL_PRODUCT_v2.zip`, `EMSR738_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 44; `areaOfInterestA` 4
- `product_type`: `GRA` 36; `DEL` 12
- `obj_type`: `Not Analysed` 33; `Image Footprint` 8; `<null>` 4; `Not Analysed - No data` 3
- `or_src_name`: `WorldView-3` 36; `Sentinel-2` 4; `<null>` 4; `GeoEye-1` 3; `SPOT-6-7` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr738/emsr738-analysis-extent/emsr738-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR738](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR738' selects this activation's. Not in it: `imageFootprintA`.
