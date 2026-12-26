# emsr931-analysis-extent: agent guide

EMSR931, Wildfire in Island of Brac, Croatia (Croatia), activated 2026-09-12. AOIs: 01 Podhume.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR931_AOI01_DEL_MONIT01_v1.zip`, `EMSR931_AOI01_DEL_PRODUCT_v1.zip`, `EMSR931_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 94; `imageFootprintA` 10; `areaOfInterestA` 3
- `product_type`: `DEL` 101; `GRA` 6
- `obj_type`: `Not Analysed` 94; `Image Footprint` 8; `<null>` 3; `Not Analysed - No data` 2
- `or_src_name`: `Legion` 100; `<null>` 3; `Sentinel-2` 3; `WorldView-3` 1

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr931/emsr931-analysis-extent/emsr931-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR931](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR931' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
