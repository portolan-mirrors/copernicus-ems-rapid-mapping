# emsr801-analysis-extent: agent guide

EMSR801, Wildfire in Poland (Poland), activated 2025-04-20. AOIs: 01 Biebrza National Park.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR801_AOI01_DEL_MONIT01_v1.zip`, `EMSR801_AOI01_DEL_MONIT02_v1.zip`, `EMSR801_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 171; `imageFootprintA` 8; `areaOfInterestA` 3
- `product_type`: `DEL` 182
- `obj_type`: `Not Analysed` 171; `Image Footprint` 7; `<null>` 3; `Not Analysed - No data` 1
- `or_src_name`: `WorldView-3` 121; `Not Applicable` 29; `Sentinel-2` 27; `<null>` 3; `Pleiades Neo` 2

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr801/emsr801-analysis-extent/emsr801-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR801](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR801' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
