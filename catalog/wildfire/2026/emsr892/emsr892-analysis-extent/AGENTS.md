# emsr892-analysis-extent: agent guide

EMSR892, Wildfire in Andalusia, Spain (Spain), activated 2026-07-10. AOIs: 01 Los Gallardos.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR892_AOI01_DEL_MONIT01_v1.zip`, `EMSR892_AOI01_DEL_PRODUCT_v1.zip`, `EMSR892_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 231; `imageFootprintA` 6; `areaOfInterestA` 3
- `product_type`: `DEL` 237; `GRA` 3
- `obj_type`: `Not Analysed` 231; `Image Footprint` 5; `<null>` 3; `Not Analysed - No data` 1
- `or_src_name`: `Not Applicable` 232; `<null>` 3; `Sentinel-2` 2; `Legion` 1; `ESRI World Imagery` 1; `WorldView-3` 1

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr892/emsr892-analysis-extent/emsr892-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR892](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR892' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
