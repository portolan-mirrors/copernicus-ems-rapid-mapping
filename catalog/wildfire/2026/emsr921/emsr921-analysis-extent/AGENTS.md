# emsr921-analysis-extent: agent guide

EMSR921, Wildfire in Aragon, Spain (Spain), activated 2026-08-15. AOIs: 01 Santa Cruz del la Seros.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR921_AOI01_DEL_MONIT01_v1.zip`, `EMSR921_AOI01_DEL_PRODUCT_v1.zip`, `EMSR921_AOI01_FEP_PRODUCT_v1.zip`, `EMSR921_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 94; `imageFootprintA` 8; `areaOfInterestA` 4
- `product_type`: `DEL` 101; `GRA` 3; `FEP` 2
- `obj_type`: `Not Analysed` 94; `Image Footprint` 7; `<null>` 4; `Not Analysed - No data` 1
- `or_src_name`: `SPOT-6-7` 55; `Sentinel-2` 47; `<null>` 4

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr921/emsr921-analysis-extent/emsr921-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR921](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR921' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
