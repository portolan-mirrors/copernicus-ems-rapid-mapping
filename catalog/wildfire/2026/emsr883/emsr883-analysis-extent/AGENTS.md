# emsr883-analysis-extent: agent guide

EMSR883, Wildfire in Greenland (Greenland, Denmark), activated 2026-06-16. AOIs: 01 Sisimiut.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR883_AOI01_DEL_PRODUCT_v1.zip`, `EMSR883_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 4; `areaOfInterestA` 2
- `product_type`: `DEL` 3; `GRA` 3
- `obj_type`: `Image Footprint` 4; `<null>` 2
- `or_src_name`: `Sentinel-2` 4; `<null>` 2

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr883/emsr883-analysis-extent/emsr883-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR883](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR883' selects this activation's. Not in it: `imageFootprintA`.
