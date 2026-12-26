# emsr806-analysis-extent: agent guide

EMSR806, Wildfires on Chios Island Greece (Greece), activated 2025-06-22. AOIs: 01 Chios, 02 Leptopoda.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR806_AOI01_DEL_MONIT01_v1.zip`, `EMSR806_AOI01_DEL_MONIT02_v1.zip`, `EMSR806_AOI01_DEL_PRODUCT_v1.zip`, `EMSR806_AOI01_FEP_PRODUCT_v1.zip`, `EMSR806_AOI02_DEL_MONIT01_v1.zip`, `EMSR806_AOI02_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 50; `imageFootprintA` 11; `areaOfInterestA` 6
- `product_type`: `DEL` 65; `FEP` 2
- `obj_type`: `Not Analysed` 50; `Image Footprint` 11; `<null>` 6
- `or_src_name`: `SPOT-6-7` 50; `Sentinel-2` 7; `<null>` 6; `Pleiades-1A-1B` 3; `Legion` 1

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr806/emsr806-analysis-extent/emsr806-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR806](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR806' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
