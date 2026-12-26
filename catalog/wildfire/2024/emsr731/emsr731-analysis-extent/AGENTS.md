# emsr731-analysis-extent: agent guide

EMSR731, Wildfire in Alpochori, Greece (Greece), activated 2024-06-23. AOIs: 01 Alpochori.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR731_AOI01_DEL_PRODUCT_v1.zip`, `EMSR731_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 5; `areaOfInterestA` 2
- `product_type`: `DEL` 4; `GRA` 3
- `obj_type`: `Image Footprint` 4; `<null>` 2; `Not Analysed - No data` 1
- `or_src_name`: `PlanetScope` 3; `<null>` 2; `WorldView-2` 1; `Pleiades Neo` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr731/emsr731-analysis-extent/emsr731-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR731](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR731' selects this activation's. Not in it: `imageFootprintA`.
