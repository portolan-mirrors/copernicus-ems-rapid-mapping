# emsr663-analysis-extent: agent guide

EMSR663, Flood in Mozambique (Mozambique), activated 2023-05-15. AOIs: 01 Burnett.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR663_AOI01_GRA_PRODUCT_v4.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 2; `areaOfInterestA` 1
- `product_type`: `GRA` 3
- `obj_type`: `Image Footprint` 2; `<null>` 1
- `or_src_name`: `Pleiades-1A-1B` 2; `<null>` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr663/emsr663-analysis-extent/emsr663-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR663](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR663' selects this activation's. Not in it: `imageFootprintA`.
