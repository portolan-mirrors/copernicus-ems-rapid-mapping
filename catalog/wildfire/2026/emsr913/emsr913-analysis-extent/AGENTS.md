# emsr913-analysis-extent: agent guide

EMSR913, Wildfire in Huelva, Spain (Spain), activated 2026-08-07. AOIs: 01 Niebla.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR913_AOI01_DEL_MONIT01_v2.zip`, `EMSR913_AOI01_DEL_MONIT02_v1.zip`, `EMSR913_AOI01_DEL_MONIT03_v1.zip`, `EMSR913_AOI01_DEL_MONIT04_v2.zip`, `EMSR913_AOI01_DEL_MONIT05_v1.zip`, `EMSR913_AOI01_DEL_MONIT06_v1.zip`, `EMSR913_AOI01_DEL_PRODUCT_v1.zip`, `EMSR913_AOI01_FEP_PRODUCT_v1.zip`, `EMSR913_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 235; `imageFootprintA` 21; `areaOfInterestA` 9
- `product_type`: `DEL` 259; `FEP` 3; `GRA` 3
- `obj_type`: `Not Analysed` 235; `Image Footprint` 18; `<null>` 9; `Not Analysed - No data` 3
- `or_src_name`: `Legion` 242; `Sentinel-2` 9; `<null>` 9; `SPOT-6-7` 2; `PlanetScope` 1; `Not Applicable` 1; `WorldView-3` 1

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr913/emsr913-analysis-extent/emsr913-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR913](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR913' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
