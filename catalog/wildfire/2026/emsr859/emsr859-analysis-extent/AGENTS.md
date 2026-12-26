# emsr859-analysis-extent: agent guide

EMSR859, Wildfires in the Biobio and Nuble Regions, Chile (Chile), activated 2026-01-21. AOIs: 01 San Rosendo, 02 Chiguaihue, 03 Santa Barbara, 04 Conception.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR859_AOI01_GRA_PRODUCT_v3.zip`, `EMSR859_AOI02_DEL_MONIT01_v1.zip`, `EMSR859_AOI02_DEL_MONIT02_v2.zip`, `EMSR859_AOI02_DEL_MONIT03_v2.zip`, `EMSR859_AOI02_DEL_PRODUCT_v1.zip`, `EMSR859_AOI02_GRA_PRODUCT_v3.zip`, `EMSR859_AOI03_DEL_MONIT01_v2.zip`, `EMSR859_AOI03_DEL_PRODUCT_v2.zip`, `EMSR859_AOI03_GRA_PRODUCT_v1.zip`, `EMSR859_AOI04_DEL_MONIT01_v1.zip`, `EMSR859_AOI04_DEL_MONIT02_v1.zip`, `EMSR859_AOI04_DEL_MONIT03_v1.zip`, `EMSR859_AOI04_DEL_PRODUCT_v2.zip`, `EMSR859_AOI04_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 142; `imageFootprintA` 36; `areaOfInterestA` 14
- `product_type`: `GRA` 150; `DEL` 42
- `obj_type`: `Not Analysed` 142; `Image Footprint` 30; `<null>` 14; `Not Analysed - No data` 6
- `or_src_name`: `SPOT-6-7` 137; `PlanetScope` 16; `<null>` 14; `Sentinel-2` 11; `ESRI World Imagery` 7; `Legion` 5; `Pleiades-1A-1B` 2

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr859/emsr859-analysis-extent/emsr859-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR859](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR859' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
