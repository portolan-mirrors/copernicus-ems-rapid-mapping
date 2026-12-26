# emsr915-analysis-extent: agent guide

EMSR915, Wildfire in Mallakaster municipality, Albania (Albania), activated 2026-08-10. AOIs: 01 Riban.

Layers `imageFootprintA`, `notAnalysedA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR915_AOI01_DEL_MONIT01_v1.zip`, `EMSR915_AOI01_DEL_MONIT02_v1.zip`, `EMSR915_AOI01_DEL_MONIT03_v1.zip`, `EMSR915_AOI01_DEL_MONIT04_v1.zip`, `EMSR915_AOI01_DEL_PRODUCT_v1.zip`, `EMSR915_AOI01_FEP_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 11; `notAnalysedA` 11; `areaOfInterestA` 5
- `product_type`: `DEL` 26; `FEP` 1
- `obj_type`: `Image Footprint` 11; `Not Analysed` 11; `<null>` 5
- `or_src_name`: `SPOT-6-7` 13; `Sentinel-2` 6; `<null>` 6; `GeoSat-2` 1; `Legion` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr915/emsr915-analysis-extent/emsr915-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR915](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR915' selects this activation's. Not in it: `imageFootprintA`, `notAnalysedA`.
