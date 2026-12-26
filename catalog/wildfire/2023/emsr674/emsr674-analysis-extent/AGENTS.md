# emsr674-analysis-extent: agent guide

EMSR674, Wildfire in Eastern Peloponnese Region, Greece (Greece), activated 2023-07-18. AOIs: 01 Isthmia.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR674_AOI01_DEL_PRODUCT_v1.zip`, `EMSR674_AOI01_FEP_PRODUCT_v2.zip`, `EMSR674_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 6; `areaOfInterestA` 3
- `product_type`: `FEP` 3; `DEL` 3; `GRA` 3
- `obj_type`: `Image Footprint` 6; `<null>` 3
- `or_src_name`: `ESRI World Imagery` 3; `<null>` 3; `Sentinel-3` 1; `Sentinel-2` 1; `Pleiades-1A-1B` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr674/emsr674-analysis-extent/emsr674-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR674](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR674' selects this activation's. Not in it: `imageFootprintA`.
