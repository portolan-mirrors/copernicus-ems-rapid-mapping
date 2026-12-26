# emsr682-analysis-extent: agent guide

EMSR682, Wildfire in Portbou, Spain (Spain), activated 2023-08-05. AOIs: 01 Portbou.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR682_AOI01_FEP_PRODUCT_v1.zip`, `EMSR682_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 3; `areaOfInterestA` 2
- `product_type`: `GRA` 3; `FEP` 2
- `obj_type`: `Image Footprint` 3; `<null>` 2
- `or_src_name`: `<null>` 2; `SPOT-6-7` 1; `Pleiades-1A-1B` 1; `Sentinel-3` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr682/emsr682-analysis-extent/emsr682-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR682](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR682' selects this activation's. Not in it: `imageFootprintA`.
