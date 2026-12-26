# emsr909-analysis-extent: agent guide

EMSR909, Wildfires in Viotia, Greece (Greece), activated 2026-07-31. AOIs: 01 Vilia.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR909_AOI01_DEL_MONIT01_v1.zip`, `EMSR909_AOI01_DEL_MONIT02_v1.zip`, `EMSR909_AOI01_DEL_MONIT03_v1.zip`, `EMSR909_AOI01_DEL_MONIT04_v1.zip`, `EMSR909_AOI01_DEL_PRODUCT_v1.zip`, `EMSR909_AOI01_FEP_PRODUCT_v1.zip`, `EMSR909_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 35; `imageFootprintA` 16; `areaOfInterestA` 7
- `product_type`: `DEL` 50; `FEP` 5; `GRA` 3
- `obj_type`: `Not Analysed` 35; `Image Footprint` 13; `<null>` 7; `Not Analysed - No data` 3
- `or_src_name`: `Sentinel-2` 19; `Legion` 16; `SPOT-6-7` 16; `<null>` 7

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr909/emsr909-analysis-extent/emsr909-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR909](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR909' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
