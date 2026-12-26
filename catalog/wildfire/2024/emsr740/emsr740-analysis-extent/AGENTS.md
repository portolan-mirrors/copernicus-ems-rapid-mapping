# emsr740-analysis-extent: agent guide

EMSR740, Wildfire in the Slavyanka Mountain, Bulgaria and Greece (Bulgaria), activated 2024-07-24. AOIs: 01 Slavyanka Mountain, 02 Karpelevo.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR740_AOI01_DEL_MONIT01_v1.zip`, `EMSR740_AOI01_DEL_MONIT02_v1.zip`, `EMSR740_AOI01_DEL_MONIT03_v1.zip`, `EMSR740_AOI01_DEL_MONIT04_v1.zip`, `EMSR740_AOI01_DEL_MONIT05_v1.zip`, `EMSR740_AOI01_DEL_MONIT06_v1.zip`, `EMSR740_AOI01_DEL_MONIT07_v1.zip`, `EMSR740_AOI01_DEL_MONIT08_v1.zip`, `EMSR740_AOI01_DEL_MONIT09_v1.zip`, `EMSR740_AOI01_DEL_MONIT10_v1.zip`, `EMSR740_AOI01_DEL_MONIT11_v1.zip`, `EMSR740_AOI01_DEL_MONIT12_v2.zip`, `EMSR740_AOI01_DEL_MONIT13_v1.zip`, `EMSR740_AOI01_DEL_MONIT14_v1.zip`, `EMSR740_AOI01_DEL_MONIT15_v1.zip`, `EMSR740_AOI01_DEL_MONIT16_v1.zip`, `EMSR740_AOI01_DEL_PRODUCT_v1.zip`, `EMSR740_AOI02_DEL_MONIT01_v1.zip`, `EMSR740_AOI02_DEL_MONIT02_v1.zip`, `EMSR740_AOI02_DEL_PRODUCT_v1.zip`, `EMSR740_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 189; `areaOfInterestA` 21
- `product_type`: `DEL` 205; `GRA` 5
- `obj_type`: `Not Analysed` 147; `Image Footprint` 42; `<null>` 21
- `or_src_name`: `Pleiades-1A-1B` 71; `WorldView-2` 48; `GeoEye-1` 33; `Sentinel-2` 27; `<null>` 21; `WorldView-3` 7; `SPOT-6-7` 3

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr740/emsr740-analysis-extent/emsr740-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR740](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR740' selects this activation's. Not in it: `imageFootprintA`.
