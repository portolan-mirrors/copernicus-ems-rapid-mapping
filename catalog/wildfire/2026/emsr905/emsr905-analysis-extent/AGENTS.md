# emsr905-analysis-extent: agent guide

EMSR905, Wildfires in Plana Baixa, Spain (Spain), activated 2026-07-26. AOIs: 01 Artana.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR905_AOI01_DEL_MONIT01_v1.zip`, `EMSR905_AOI01_DEL_MONIT02_v1.zip`, `EMSR905_AOI01_DEL_MONIT03_v1.zip`, `EMSR905_AOI01_DEL_MONIT04_v1.zip`, `EMSR905_AOI01_DEL_PRODUCT_v1.zip`, `EMSR905_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 544; `imageFootprintA` 15; `areaOfInterestA` 6
- `product_type`: `DEL` 561; `GRA` 4
- `obj_type`: `Not Analysed` 544; `Image Footprint` 13; `<null>` 6; `Not Analysed - No data` 2
- `or_src_name`: `Not Applicable` 292; `Legion` 257; `Sentinel-2` 7; `<null>` 6; `SPOT-6-7` 2; `WorldView-2` 1

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr905/emsr905-analysis-extent/emsr905-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR905](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR905' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
