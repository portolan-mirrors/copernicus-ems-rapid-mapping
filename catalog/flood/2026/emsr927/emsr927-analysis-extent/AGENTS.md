# emsr927-analysis-extent: agent guide

EMSR927, Flood in Nepal (Nepal), activated 2026-08-26. AOIs: 01 Syapru Besi, 02 Timure, 03 Bidur, 05 Phosretar.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR927_AOI01_GRA_PRODUCT_v1.zip`, `EMSR927_AOI02_GRA_PRODUCT_v2.zip`, `EMSR927_AOI03_GRA_MONIT01_v1.zip`, `EMSR927_AOI03_GRA_PRODUCT_v1.zip`, `EMSR927_AOI05_GRA_MONIT01_v2.zip`, `EMSR927_AOI05_GRA_PRODUCT_v3.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 74; `imageFootprintA` 18; `areaOfInterestA` 6
- `product_type`: `GRA` 98
- `obj_type`: `Not Analysed` 74; `Image Footprint` 18; `<null>` 6
- `or_src_name`: `Legion` 30; `Pleiades-1A-1B` 28; `Pleiades Neo` 19; `<null>` 6; `ALOS` 6; `ESRI World Imagery` 4; `Not Applicable` 2; `RESURSP` 1; `WorldView-3` 1; `PERUSAT` 1

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr927/emsr927-analysis-extent/emsr927-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR927](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR927' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
