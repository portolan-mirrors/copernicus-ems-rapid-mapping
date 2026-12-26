# emsr896-analysis-extent: agent guide

EMSR896, Wildfire in Aragon, Spain (Spain), activated 2026-07-16. AOIs: 01 Asin.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR896_AOI01_DEL_MONIT01_v1.zip`, `EMSR896_AOI01_DEL_MONIT02_v1.zip`, `EMSR896_AOI01_DEL_PRODUCT_v1.zip`, `EMSR896_AOI01_FEP_PRODUCT_v2.zip`, `EMSR896_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 809; `imageFootprintA` 12; `areaOfInterestA` 5
- `product_type`: `DEL` 820; `GRA` 4; `FEP` 2
- `obj_type`: `Not Analysed` 809; `Image Footprint` 9; `<null>` 5; `Not Analysed - No data` 3
- `or_src_name`: `Not Applicable` 802; `Legion` 10; `Sentinel-2` 6; `<null>` 5; `SPOT-6-7` 2; `ESRI World Imagery` 1

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr896/emsr896-analysis-extent/emsr896-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR896](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR896' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
