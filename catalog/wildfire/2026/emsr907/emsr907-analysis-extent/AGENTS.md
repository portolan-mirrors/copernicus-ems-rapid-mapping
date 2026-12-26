# emsr907-analysis-extent: agent guide

EMSR907, Wildfires in Crete Island, Greece (Greece), activated 2026-07-30. AOIs: 01 Agia Galini.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR907_AOI01_DEL_PRODUCT_v1.zip`, `EMSR907_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 80; `imageFootprintA` 4; `areaOfInterestA` 2
- `product_type`: `DEL` 83; `GRA` 3
- `obj_type`: `Not Analysed` 80; `Image Footprint` 4; `<null>` 2
- `or_src_name`: `Sentinel-2` 82; `<null>` 2; `WorldView-3` 1; `SPOT-6-7` 1

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr907/emsr907-analysis-extent/emsr907-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR907](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR907' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
