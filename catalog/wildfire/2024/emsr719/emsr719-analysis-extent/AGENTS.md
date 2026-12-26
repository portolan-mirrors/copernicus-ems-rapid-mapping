# emsr719-analysis-extent: agent guide

EMSR719, Wildfire in Tàrbena, Alicante, Spain (Spain), activated 2024-04-16. AOIs: 01 Tàrbena.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR719_AOI01_DEL_PRODUCT_v2.zip`, `EMSR719_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 4; `areaOfInterestA` 2
- `product_type`: `GRA` 3; `DEL` 3
- `obj_type`: `Image Footprint` 4; `<null>` 2
- `or_src_name`: `<null>` 2; `Pleiades-1A-1B` 1; `PlanetScope` 1; `WorldView-2` 1; `Sentinel-2` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr719/emsr719-analysis-extent/emsr719-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR719](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR719' selects this activation's. Not in it: `imageFootprintA`.
