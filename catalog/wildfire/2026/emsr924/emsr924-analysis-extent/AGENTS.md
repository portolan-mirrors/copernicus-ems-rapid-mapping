# emsr924-analysis-extent: agent guide

EMSR924, Wildfire in Friuli, Italy (Italy), activated 2026-08-16. AOIs: 01 Tolmezzo.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR924_AOI01_DEL_MONIT01_v1.zip`, `EMSR924_AOI01_DEL_PRODUCT_v2.zip`, `EMSR924_AOI01_FEP_PRODUCT_v1.zip`, `EMSR924_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 60; `imageFootprintA` 8; `areaOfInterestA` 4
- `product_type`: `DEL` 51; `GRA` 19; `FEP` 2
- `obj_type`: `Not Analysed` 60; `Image Footprint` 7; `<null>` 4; `Not Analysed - No data` 1
- `or_src_name`: `Legion` 64; `Sentinel-2` 4; `<null>` 4

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr924/emsr924-analysis-extent/emsr924-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR924](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR924' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
