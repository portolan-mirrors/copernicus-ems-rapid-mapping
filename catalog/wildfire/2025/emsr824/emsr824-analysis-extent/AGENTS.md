# emsr824-analysis-extent: agent guide

EMSR824, Wildfire in Portugal (Portugal), activated 2025-07-29. AOIs: 01 Arouca, 02 Ponte da Barca, 03 Vila Real.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR824_AOI01_DEL_MONIT01_v1.zip`, `EMSR824_AOI01_DEL_MONIT02_v1.zip`, `EMSR824_AOI01_DEL_PRODUCT_v1.zip`, `EMSR824_AOI02_DEL_MONIT01_v1.zip`, `EMSR824_AOI02_DEL_MONIT02_v1.zip`, `EMSR824_AOI02_DEL_MONIT03_v1.zip`, `EMSR824_AOI02_DEL_MONIT04_v1.zip`, `EMSR824_AOI02_DEL_MONIT05_v1.zip`, `EMSR824_AOI02_DEL_MONIT06_v1.zip`, `EMSR824_AOI02_DEL_PRODUCT_v1.zip`, `EMSR824_AOI02_FEP_PRODUCT_v1.zip`, `EMSR824_AOI03_DEL_MONIT01_v1.zip`, `EMSR824_AOI03_DEL_MONIT02_v1.zip`, `EMSR824_AOI03_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 37; `imageFootprintA` 30; `areaOfInterestA` 14
- `product_type`: `DEL` 79; `FEP` 2
- `obj_type`: `Not Analysed` 37; `Image Footprint` 27; `<null>` 14; `Not Analysed - No data` 3
- `or_src_name`: `SPOT-6-7` 25; `GeoSat-2` 17; `Sentinel-2` 14; `<null>` 14; `Pleiades-1A-1B` 5; `Legion` 3; `WorldView-3` 2; `WorldView-2` 1

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr824/emsr824-analysis-extent/emsr824-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR824](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR824' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
