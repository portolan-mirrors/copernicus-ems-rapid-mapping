# emsr887-analysis-extent: agent guide

EMSR887, Wildfire in Congosto, Spain (Spain), activated 2026-07-03. AOIs: 01 Congosto.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR887_AOI01_DEL_PRODUCT_v1.zip`, `EMSR887_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 4; `areaOfInterestA` 2
- `product_type`: `DEL` 3; `GRA` 3
- `obj_type`: `Image Footprint` 4; `<null>` 2
- `or_src_name`: `Sentinel-2` 3; `<null>` 2; `Legion` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr887/emsr887-analysis-extent/emsr887-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR887](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR887' selects this activation's. Not in it: `imageFootprintA`.
