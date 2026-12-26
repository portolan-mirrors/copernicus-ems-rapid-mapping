# emsr889-analysis-extent: agent guide

EMSR889, Wildfire in Pyrenees Regional Park, France (France), activated 2026-07-07. AOIs: 01 Trevillach.

Layers `imageFootprintA`, `areaOfInterestA`, `notAnalysedA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR889_AOI01_FEP_PRODUCT_v1.zip`, `EMSR889_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 5; `areaOfInterestA` 2; `notAnalysedA` 1
- `product_type`: `GRA` 5; `FEP` 3
- `obj_type`: `Image Footprint` 3; `Not Analysed - No data` 2; `<null>` 2; `Not Analysed` 1
- `or_src_name`: `Legion` 3; `Sentinel-2` 3; `<null>` 2

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr889/emsr889-analysis-extent/emsr889-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR889](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR889' selects this activation's. Not in it: `imageFootprintA`, `notAnalysedA`.
