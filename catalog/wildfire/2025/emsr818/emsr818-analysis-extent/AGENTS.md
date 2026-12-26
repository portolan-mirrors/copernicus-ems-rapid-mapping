# emsr818-analysis-extent: agent guide

EMSR818, Wildfire in Kythira Island, Greece (Greece), activated 2025-07-26. AOIs: 01 Kythira.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR818_AOI01_DEL_MONIT01_v1.zip`, `EMSR818_AOI01_DEL_MONIT02_v1.zip`, `EMSR818_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 10; `imageFootprintA` 6; `areaOfInterestA` 3
- `product_type`: `DEL` 19
- `obj_type`: `Not Analysed` 10; `Image Footprint` 6; `<null>` 3
- `or_src_name`: `WorldView-2` 12; `Sentinel-2` 3; `<null>` 3; `SPOT-6-7` 1

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr818/emsr818-analysis-extent/emsr818-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR818](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR818' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
