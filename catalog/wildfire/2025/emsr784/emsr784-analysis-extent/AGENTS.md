# emsr784-analysis-extent: agent guide

EMSR784, Wildfire in New Caledonia, France (France), activated 2025-01-08. AOIs: 01 Prony.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR784_AOI01_DEL_MONIT01_v2.zip`, `EMSR784_AOI01_DEL_MONIT02_v2.zip`, `EMSR784_AOI01_DEL_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 1,277; `areaOfInterestA` 3
- `product_type`: `DEL` 1,280
- `obj_type`: `Not Analysed` 1,268; `Image Footprint` 8; `<null>` 3; `Not Analysed - No data` 1
- `or_src_name`: `SPOT-6-7` 974; `PlanetScope` 249; `Pleiades-1A-1B` 51; `Sentinel-2` 3; `<null>` 3

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr784/emsr784-analysis-extent/emsr784-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR784](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR784' selects this activation's. Not in it: `imageFootprintA`.
