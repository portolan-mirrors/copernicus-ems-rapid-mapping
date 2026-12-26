# emsr796-analysis-extent: agent guide

EMSR796, Flood In Ecuador (Ecuador), activated 2025-03-18. AOIs: 01 Celica, 02 Portovelo, 03 San Roque, 04 Chaguarpamba, 05 Balsas, 06 Milagro, 07 Olmedo.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR796_AOI01_GRA_MONIT01_v1.zip`, `EMSR796_AOI01_GRA_MONIT02_v1.zip`, `EMSR796_AOI01_GRA_PRODUCT_v2.zip`, `EMSR796_AOI02_GRA_MONIT01_v1.zip`, `EMSR796_AOI02_GRA_MONIT02_v1.zip`, `EMSR796_AOI02_GRA_PRODUCT_v1.zip`, `EMSR796_AOI03_GRA_MONIT01_v2.zip`, `EMSR796_AOI03_GRA_MONIT02_v1.zip`, `EMSR796_AOI03_GRA_PRODUCT_v1.zip`, `EMSR796_AOI04_GRA_PRODUCT_v1.zip`, `EMSR796_AOI05_DEL_PRODUCT_v1.zip`, `EMSR796_AOI05_GRA_PRODUCT_v1.zip`, `EMSR796_AOI06_DEL_MONIT01_v2.zip`, `EMSR796_AOI06_DEL_MONIT02_v1.zip`, `EMSR796_AOI06_DEL_PRODUCT_v1.zip`, `EMSR796_AOI07_GRA_MONIT01_v1.zip`, `EMSR796_AOI07_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 284; `imageFootprintA` 189; `areaOfInterestA` 17
- `product_type`: `GRA` 473; `DEL` 17
- `obj_type`: `Not Analysed` 422; `Image Footprint` 49; `<null>` 17; `Not Analysed - No data` 2
- `or_src_name`: `Pleiades Neo` 259; `Not Applicable` 158; `Pleiades-1A-1B` 28; `WorldView-3` 19; `<null>` 17; `ICEYE` 4; `GeoEye-1` 3; `COSMO-SkyMed Second Generation` 2

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr796/emsr796-analysis-extent/emsr796-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR796](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR796' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
