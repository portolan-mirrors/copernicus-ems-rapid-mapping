# emsr694-analysis-extent: agent guide

EMSR694, Flood in Spain (Spain), activated 2023-09-07. AOIs: 02 Calalberche, 03 El Alamo.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR694_AOI02_GRA_PRODUCT_v1.zip`, `EMSR694_AOI03_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 100; `areaOfInterestA` 2
- `product_type`: `GRA` 102
- `obj_type`: `Not Analysed` 95; `Image Footprint` 4; `<null>` 2; `Not Analysed - No data` 1
- `or_src_name`: `Pleiades-1A-1B` 99; `<null>` 2; `ESRI World Imagery` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr694/emsr694-analysis-extent/emsr694-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR694](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR694' selects this activation's. Not in it: `imageFootprintA`.
