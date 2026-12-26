# emsr935-analysis-extent: agent guide

EMSR935, Flood in Alicante-Valencia Regions, Spain (Spain), activated 2026-10-19. AOIs: 01 Moraira, 02 Gandia.

Layers `imageFootprintA`, `areaOfInterestA`, `notAnalysedA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR935_AOI01_DEL_PRODUCT_v1.zip`, `EMSR935_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 5; `areaOfInterestA` 2; `notAnalysedA` 1
- `product_type`: `DEL` 4; `GRA` 4
- `obj_type`: `Image Footprint` 5; `<null>` 2; `Not Analysed` 1
- `or_src_name`: `SPOT-6-7` 3; `<null>` 2; `ESRI World Imagery` 2; `GeoEye-1` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr935/emsr935-analysis-extent/emsr935-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR935](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR935' selects this activation's. Not in it: `imageFootprintA`, `notAnalysedA`.
