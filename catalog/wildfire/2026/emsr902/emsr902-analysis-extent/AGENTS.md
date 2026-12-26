# emsr902-analysis-extent: agent guide

EMSR902, Wildfire in Biscarrosse, France (France), activated 2026-07-24. AOIs: 01 Biscarrosse.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR902_AOI01_DEL_MONIT01_v2.zip`, `EMSR902_AOI01_DEL_PRODUCT_v1.zip`, `EMSR902_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 133; `imageFootprintA` 9; `areaOfInterestA` 3
- `product_type`: `DEL` 140; `GRA` 5
- `obj_type`: `Not Analysed` 133; `Image Footprint` 8; `<null>` 3; `Not Analysed - No data` 1
- `or_src_name`: `Sentinel-2` 131; `Legion` 11; `<null>` 3

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr902/emsr902-analysis-extent/emsr902-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR902](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR902' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
