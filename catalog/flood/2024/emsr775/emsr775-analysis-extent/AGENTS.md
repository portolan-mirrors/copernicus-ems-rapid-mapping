# emsr775-analysis-extent: agent guide

EMSR775, Flood in Norway (Norway), activated 2024-10-30. AOIs: 11 Viksdalen.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR775_AOI11_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 2; `areaOfInterestA` 1
- `product_type`: `DEL` 3
- `obj_type`: `Image Footprint` 2; `<null>` 1
- `or_src_name`: `Pleiades-1A-1B` 2; `<null>` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr775/emsr775-analysis-extent/emsr775-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR775](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR775' selects this activation's. Not in it: `imageFootprintA`.
