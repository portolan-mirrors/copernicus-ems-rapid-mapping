# emsr799-analysis-extent: agent guide

EMSR799, Flood in Bolivia (Bolivia), activated 2025-04-11. AOIs: 02 Rio Desaguadero, 03 Rio Mamore, 04 Toledo.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR799_AOI02_DEL_PRODUCT_v1.zip`, `EMSR799_AOI02_FEP_PRODUCT_v1.zip`, `EMSR799_AOI03_DEL_PRODUCT_v1.zip`, `EMSR799_AOI03_FEP_PRODUCT_v1.zip`, `EMSR799_AOI03_GRA_PRODUCT_v1.zip`, `EMSR799_AOI04_DEL_PRODUCT_v1.zip`, `EMSR799_AOI04_FEP_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 44; `imageFootprintA` 13; `areaOfInterestA` 7
- `product_type`: `GRA` 48; `DEL` 9; `FEP` 7
- `obj_type`: `Not Analysed` 44; `Image Footprint` 13; `<null>` 7
- `or_src_name`: `Pleiades-1A-1B` 46; `<null>` 7; `Sentinel-2` 6; `Sentinel-1` 3; `ICEYE` 1; `WorldView-3` 1

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr799/emsr799-analysis-extent/emsr799-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR799](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR799' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
