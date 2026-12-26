# emsr835-analysis-extent: agent guide

EMSR835, Wildfire in Ipeiros, Greece (Greece), activated 2025-08-12. AOIs: 01 Gymnotopos.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR835_AOI01_DEL_MONIT01_v1.zip`, `EMSR835_AOI01_DEL_MONIT02_v2.zip`, `EMSR835_AOI01_DEL_PRODUCT_v2.zip`, `EMSR835_AOI01_FEP_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 89; `imageFootprintA` 10; `areaOfInterestA` 4
- `product_type`: `DEL` 100; `FEP` 3
- `obj_type`: `Not Analysed` 89; `Image Footprint` 7; `<null>` 4; `Not Analysed - No data` 3
- `or_src_name`: `GeoEye-1` 71; `SPOT-6-7` 20; `<null>` 4; `Sentinel-2` 3; `WorldView-2` 3; `PlanetScope` 2

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr835/emsr835-analysis-extent/emsr835-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR835](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR835' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
