# emsr816-analysis-extent: agent guide

EMSR816, Wildfire in Albania (Albania), activated 2025-07-23. AOIs: 01 Gure Lure, 02 Dukat.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR816_AOI01_DEL_MONIT01_v1.zip`, `EMSR816_AOI01_DEL_MONIT02_v1.zip`, `EMSR816_AOI01_DEL_MONIT03_v1.zip`, `EMSR816_AOI01_DEL_MONIT04_v2.zip`, `EMSR816_AOI01_DEL_PRODUCT_v1.zip`, `EMSR816_AOI01_FEP_PRODUCT_v1.zip`, `EMSR816_AOI01_GRA_PRODUCT_v1.zip`, `EMSR816_AOI02_DEL_MONIT01_v1.zip`, `EMSR816_AOI02_DEL_PRODUCT_v1.zip`, `EMSR816_AOI02_FEP_PRODUCT_v1.zip`, `EMSR816_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 202; `imageFootprintA` 20; `areaOfInterestA` 11
- `product_type`: `DEL` 188; `GRA` 41; `FEP` 4
- `obj_type`: `Not Analysed` 202; `Image Footprint` 20; `<null>` 11
- `or_src_name`: `WorldView-3` 138; `Pleiades-1A-1B` 36; `SPOT-6-7` 28; `Sentinel-2` 16; `<null>` 11; `GeoSat-2` 3; `Pleiades Neo` 1

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr816/emsr816-analysis-extent/emsr816-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR816](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR816' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
