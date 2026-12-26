# emsr929-analysis-extent: agent guide

EMSR929, Wildfire in Trapezitsa Mountain, Greece (Greece), activated 2026-09-06. AOIs: 01 Konitsa.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR929_AOI01_DEL_MONIT01_v1.zip`, `EMSR929_AOI01_DEL_MONIT02_v1.zip`, `EMSR929_AOI01_DEL_MONIT03_v1.zip`, `EMSR929_AOI01_DEL_MONIT04_v1.zip`, `EMSR929_AOI01_DEL_MONIT05_v1.zip`, `EMSR929_AOI01_DEL_PRODUCT_v1.zip`, `EMSR929_AOI01_FEP_PRODUCT_v1.zip`, `EMSR929_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 62; `imageFootprintA` 15; `areaOfInterestA` 8
- `product_type`: `DEL` 80; `GRA` 3; `FEP` 2
- `obj_type`: `Not Analysed` 62; `Image Footprint` 15; `<null>` 8
- `or_src_name`: `Legion` 51; `Sentinel-2` 25; `<null>` 8; `WorldView-2` 1

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr929/emsr929-analysis-extent/emsr929-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR929](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR929' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
