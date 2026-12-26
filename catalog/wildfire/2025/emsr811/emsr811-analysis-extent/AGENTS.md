# emsr811-analysis-extent: agent guide

EMSR811, Wildfire in Latakia, Syria (Syria), activated 2025-07-07. AOIs: 01 Turkmen Mountain.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR811_AOI01_DEL_MONIT01_v2.zip`, `EMSR811_AOI01_DEL_MONIT02_v2.zip`, `EMSR811_AOI01_DEL_MONIT03_v2.zip`, `EMSR811_AOI01_DEL_MONIT04_v2.zip`, `EMSR811_AOI01_DEL_MONIT05_v2.zip`, `EMSR811_AOI01_DEL_MONIT06_v1.zip`, `EMSR811_AOI01_DEL_MONIT07_v1.zip`, `EMSR811_AOI01_DEL_PRODUCT_v2.zip`, `EMSR811_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 9,803; `imageFootprintA` 24; `areaOfInterestA` 9
- `product_type`: `DEL` 9,830; `GRA` 6
- `obj_type`: `Not Analysed` 9,803; `Image Footprint` 21; `<null>` 9; `Not Analysed - No data` 3
- `or_src_name`: `SPOT-6-7` 5,324; `GeoEye-1` 4,320; `Pleiades-1A-1B` 170; `<null>` 9; `Sentinel-2` 9; `ESRI World Imagery` 1; `WorldView-3` 1; `WorldView-2` 1; `Pleiades Neo` 1

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr811/emsr811-analysis-extent/emsr811-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR811](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR811' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
