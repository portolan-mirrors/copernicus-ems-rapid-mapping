# emsr836-analysis-extent: agent guide

EMSR836, Wildfires in Montenegro (Montenegro), activated 2025-08-15. AOIs: 01 Podgorica Region, 02 Korita, 03 Dresaj, 04 Danilovgrad North, 05 Rastovac, 06 Canj Kufin.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR836_AOI01_DEL_MONIT01_v1.zip`, `EMSR836_AOI01_DEL_PRODUCT_v1.zip`, `EMSR836_AOI01_FEP_PRODUCT_v1.zip`, `EMSR836_AOI01_GRA_PRODUCT_v2.zip`, `EMSR836_AOI02_DEL_MONIT01_v1.zip`, `EMSR836_AOI02_DEL_PRODUCT_v2.zip`, `EMSR836_AOI02_GRA_PRODUCT_v1.zip`, `EMSR836_AOI03_DEL_PRODUCT_v1.zip`, `EMSR836_AOI03_GRA_PRODUCT_v1.zip`, `EMSR836_AOI04_DEL_MONIT01_v1.zip`, `EMSR836_AOI04_DEL_PRODUCT_v2.zip`, `EMSR836_AOI04_FEP_PRODUCT_v1.zip`, `EMSR836_AOI04_GRA_PRODUCT_v2.zip`, `EMSR836_AOI05_DEL_MONIT01_v1.zip`, `EMSR836_AOI05_DEL_PRODUCT_v1.zip`, `EMSR836_AOI05_FEP_PRODUCT_v1.zip`, `EMSR836_AOI05_GRA_PRODUCT_v1.zip`, `EMSR836_AOI06_FEP_PRODUCT_v1.zip`, `EMSR836_AOI06_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 221; `imageFootprintA` 37; `areaOfInterestA` 19
- `product_type`: `DEL` 178; `GRA` 51; `FEP` 48
- `obj_type`: `Not Analysed` 221; `Image Footprint` 35; `<null>` 19; `Not Analysed - No data` 2
- `or_src_name`: `Sentinel-2` 54; `Pleiades Neo` 54; `Pleiades-1A-1B` 50; `Legion` 45; `GeoEye-1` 27; `SPOT-6-7` 23; `<null>` 19; `ESRI World Imagery` 4; `WorldView-3` 1

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr836/emsr836-analysis-extent/emsr836-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR836](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR836' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
