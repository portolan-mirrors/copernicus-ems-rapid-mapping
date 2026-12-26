# emsr853-analysis-extent: agent guide

EMSR853, Flood in  Bolivia (Bolivia), activated 2025-12-16. AOIs: 01 Portachuelo, 02 Santa Rosa del Sara, 04 El Torno, 06 Montero, 07 Warnes, 08 La Caranda.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR853_AOI01_DEL_PRODUCT_v1.zip`, `EMSR853_AOI02_DEL_MONIT01_v1.zip`, `EMSR853_AOI02_DEL_PRODUCT_v2.zip`, `EMSR853_AOI04_GRA_MONIT01_v1.zip`, `EMSR853_AOI04_GRA_PRODUCT_v1.zip`, `EMSR853_AOI06_GRA_MONIT01_v1.zip`, `EMSR853_AOI06_GRA_PRODUCT_v1.zip`, `EMSR853_AOI07_DEL_PRODUCT_v1.zip`, `EMSR853_AOI08_DEL_MONIT01_v1.zip`, `EMSR853_AOI08_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 85; `imageFootprintA` 33; `areaOfInterestA` 10
- `product_type`: `GRA` 100; `DEL` 28
- `obj_type`: `Not Analysed` 85; `Image Footprint` 23; `Not Analysed - No data` 10; `<null>` 10
- `or_src_name`: `Pleiades-1A-1B` 64; `WorldView-3` 24; `COSMO-SkyMed` 12; `<null>` 10; `Sentinel-2` 6; `ESRI World Imagery` 4; `PAZ-1` 2; `Sentinel-1` 2; `Legion` 2; `WorldView-2` 2

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr853/emsr853-analysis-extent/emsr853-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR853](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR853' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
