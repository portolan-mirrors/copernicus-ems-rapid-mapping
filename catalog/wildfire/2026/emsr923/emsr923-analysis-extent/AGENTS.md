# emsr923-analysis-extent: agent guide

EMSR923, Wildfire In Skyros, Greece (Greece), activated 2026-08-15. AOIs: 01 Atsitsa.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR923_AOI01_DEL_MONIT01_v1.zip`, `EMSR923_AOI01_DEL_MONIT02_v1.zip`, `EMSR923_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 30; `imageFootprintA` 7; `areaOfInterestA` 3
- `product_type`: `DEL` 40
- `obj_type`: `Not Analysed` 30; `Image Footprint` 6; `<null>` 3; `Not Analysed - No data` 1
- `or_src_name`: `Legion` 33; `Sentinel-2` 3; `<null>` 3; `SPOT-6-7` 1

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr923/emsr923-analysis-extent/emsr923-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR923](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR923' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
