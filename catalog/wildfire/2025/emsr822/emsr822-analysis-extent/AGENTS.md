# emsr822-analysis-extent: agent guide

EMSR822, Wildfire in Bulgaria and Republic of Serbia (Bulgaria), activated 2025-07-26. AOIs: 01 Rani lug, 02 Strumiany, 03 Lesovo.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR822_AOI01_DEL_PRODUCT_v1.zip`, `EMSR822_AOI02_DEL_MONIT01_v1.zip`, `EMSR822_AOI02_DEL_MONIT02_v1.zip`, `EMSR822_AOI02_DEL_MONIT03_v1.zip`, `EMSR822_AOI02_DEL_MONIT04_v1.zip`, `EMSR822_AOI02_DEL_PRODUCT_v1.zip`, `EMSR822_AOI02_FEP_PRODUCT_v1.zip`, `EMSR822_AOI02_GRA_PRODUCT_v1.zip`, `EMSR822_AOI03_DEL_PRODUCT_v1.zip`, `EMSR822_AOI03_FEP_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 356; `imageFootprintA` 20; `areaOfInterestA` 10
- `product_type`: `DEL` 375; `GRA` 6; `FEP` 5
- `obj_type`: `Not Analysed` 356; `Image Footprint` 20; `<null>` 10
- `or_src_name`: `SPOT-6-7` 243; `GeoSat-2` 92; `WorldView-2` 26; `<null>` 10; `Sentinel-2` 10; `GeoEye-1` 3; `Pleiades Neo` 2

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr822/emsr822-analysis-extent/emsr822-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR822](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR822' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
