# emsr917-analysis-extent: agent guide

EMSR917, Wildfire in Lura National Park, Albania (Albania), activated 2026-08-12. AOIs: 01 Lura National Park, 02 Kruje.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR917_AOI01_DEL_MONIT01_v1.zip`, `EMSR917_AOI01_DEL_MONIT02_v1.zip`, `EMSR917_AOI01_DEL_MONIT03_v1.zip`, `EMSR917_AOI01_DEL_MONIT04_v1.zip`, `EMSR917_AOI01_DEL_MONIT05_v1.zip`, `EMSR917_AOI01_DEL_MONIT06_v1.zip`, `EMSR917_AOI01_DEL_MONIT07_v1.zip`, `EMSR917_AOI01_DEL_PRODUCT_v1.zip`, `EMSR917_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 332; `imageFootprintA` 18; `areaOfInterestA` 9
- `product_type`: `DEL` 356; `GRA` 3
- `obj_type`: `Not Analysed` 332; `Image Footprint` 18; `<null>` 9
- `or_src_name`: `Legion` 317; `SPOT-6-7` 16; `<null>` 9; `Sentinel-2` 8; `ESRI World Imagery` 8; `Pleiades-1A-1B` 1

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr917/emsr917-analysis-extent/emsr917-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR917](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR917' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
