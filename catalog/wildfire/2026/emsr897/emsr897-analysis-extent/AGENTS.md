# emsr897-analysis-extent: agent guide

EMSR897, Wildfire in Tintwistle, United Kingdom (United Kingdom), activated 2026-07-17. AOIs: 01 Tintwistle Moor.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR897_AOI01_DEL_PRODUCT_v1.zip`, `EMSR897_AOI01_FEP_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 159; `imageFootprintA` 4; `areaOfInterestA` 2
- `product_type`: `DEL` 162; `FEP` 3
- `obj_type`: `Not Analysed` 159; `Image Footprint` 4; `<null>` 2
- `or_src_name`: `WorldView-3` 160; `Sentinel-2` 3; `<null>` 2

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr897/emsr897-analysis-extent/emsr897-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR897](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR897' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
