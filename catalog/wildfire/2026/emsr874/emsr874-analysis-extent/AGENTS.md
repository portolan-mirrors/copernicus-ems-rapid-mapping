# emsr874-analysis-extent: agent guide

EMSR874, Wildfire in Rhineland-Palatinate, Germany (Germany), activated 2026-05-02. AOIs: 01 Friesenhagen.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR874_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 4; `imageFootprintA` 2; `areaOfInterestA` 1
- `product_type`: `GRA` 7
- `obj_type`: `Not Analysed` 4; `Image Footprint` 2; `<null>` 1
- `or_src_name`: `Pleiades-1A-1B` 6; `<null>` 1

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr874/emsr874-analysis-extent/emsr874-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR874](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR874' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
