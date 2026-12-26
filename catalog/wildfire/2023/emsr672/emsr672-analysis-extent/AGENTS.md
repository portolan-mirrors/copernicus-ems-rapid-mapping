# emsr672-analysis-extent: agent guide

EMSR672, Wildfire in Attica, Greece (Greece), activated 2023-07-17. AOIs: 01 Kouvaras.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR672_AOI01_DEL_PRODUCT_v1.zip`, `EMSR672_AOI01_GRA_PRODUCT_v3.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 5; `areaOfInterestA` 2
- `product_type`: `DEL` 4; `GRA` 3
- `obj_type`: `Image Footprint` 4; `<null>` 2; `Not Analysed - No data` 1
- `or_src_name`: `Pleiades-1A-1B` 3; `<null>` 2; `ESRI World Imagery` 2

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr672/emsr672-analysis-extent/emsr672-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR672](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR672' selects this activation's. Not in it: `imageFootprintA`.
