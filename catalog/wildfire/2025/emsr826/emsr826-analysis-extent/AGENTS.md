# emsr826-analysis-extent: agent guide

EMSR826, Wildfire in Spain (Spain), activated 2025-08-08. AOIs: 01 El Arenal.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR826_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 2; `areaOfInterestA` 1
- `product_type`: `GRA` 3
- `obj_type`: `Image Footprint` 2; `<null>` 1
- `or_src_name`: `Pleiades-1A-1B` 1; `GeoEye-1` 1; `<null>` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr826/emsr826-analysis-extent/emsr826-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR826](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR826' selects this activation's. Not in it: `imageFootprintA`.
