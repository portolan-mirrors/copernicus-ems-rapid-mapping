# emsr858-analysis-extent: agent guide

EMSR858, Flood in  Southern Italy (Italy), activated 2026-01-19. AOIs: 08 Muravera, 10 Orosei, 12 Capo Comino, 13 Quirra, 14 Capoterra.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR858_AOI08_DEL_PRODUCT_v1.zip`, `EMSR858_AOI08_GRA_PRODUCT_v1.zip`, `EMSR858_AOI10_DEL_PRODUCT_v1.zip`, `EMSR858_AOI10_GRA_PRODUCT_v1.zip`, `EMSR858_AOI12_GRA_PRODUCT_v1.zip`, `EMSR858_AOI13_DEL_PRODUCT_v1.zip`, `EMSR858_AOI14_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 22; `imageFootprintA` 15; `areaOfInterestA` 7
- `product_type`: `GRA` 35; `DEL` 9
- `obj_type`: `Not Analysed` 22; `Image Footprint` 15; `<null>` 7
- `or_src_name`: `Pleiades Neo` 22; `<null>` 7; `Pleiades-1A-1B` 4; `ICEYE` 3; `Sentinel-2` 3; `ESRI World Imagery` 2; `WorldView-3` 2; `WorldView-2` 1

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr858/emsr858-analysis-extent/emsr858-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR858](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR858' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
