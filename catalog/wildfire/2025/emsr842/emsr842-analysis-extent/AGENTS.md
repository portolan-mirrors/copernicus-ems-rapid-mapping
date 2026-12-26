# emsr842-analysis-extent: agent guide

EMSR842, Wildfire in Spain and Portugal (Spain), activated 2025-09-19. AOIs: 01 Zamora, 02 Pendilla de Arbas.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR842_AOI01_GRA_PRODUCT_v1.zip`, `EMSR842_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 4; `imageFootprintA` 4; `areaOfInterestA` 2
- `product_type`: `GRA` 10
- `obj_type`: `Not Analysed` 4; `Image Footprint` 4; `<null>` 2
- `or_src_name`: `GeoSat-2` 5; `<null>` 2; `ESRI World Imagery` 1; `Pleiades-1A-1B` 1; `WorldView-3` 1

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr842/emsr842-analysis-extent/emsr842-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR842](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR842' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
