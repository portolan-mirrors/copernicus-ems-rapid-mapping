# emsr743-analysis-extent: agent guide

EMSR743, Wildfire in Central Greece, Greece (Greece), activated 2024-07-30. AOIs: 01 Petries.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR743_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 2; `areaOfInterestA` 1
- `product_type`: `GRA` 3
- `obj_type`: `Image Footprint` 2; `<null>` 1
- `or_src_name`: `ESRI World Imagery` 1; `GeoEye-1` 1; `<null>` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr743/emsr743-analysis-extent/emsr743-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR743](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR743' selects this activation's. Not in it: `imageFootprintA`.
