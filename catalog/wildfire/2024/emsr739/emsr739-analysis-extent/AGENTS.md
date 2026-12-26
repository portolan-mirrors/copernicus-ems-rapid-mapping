# emsr739-analysis-extent: agent guide

EMSR739, Wildfires in Slovenia (Slovenia), activated 2024-07-18. AOIs: 01 Lipa.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR739_AOI01_DEL_PRODUCT_v1.zip`, `EMSR739_AOI01_FEP_PRODUCT_v2.zip`, `EMSR739_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 9; `areaOfInterestA` 3
- `product_type`: `DEL` 6; `FEP` 3; `GRA` 3
- `obj_type`: `Image Footprint` 6; `<null>` 3; `Not Analysed - No data` 3
- `or_src_name`: `Sentinel-2` 7; `<null>` 3; `Sentinel-3` 1; `Pleiades-1A-1B` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr739/emsr739-analysis-extent/emsr739-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR739](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR739' selects this activation's. Not in it: `imageFootprintA`.
