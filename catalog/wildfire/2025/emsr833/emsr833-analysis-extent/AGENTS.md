# emsr833-analysis-extent: agent guide

EMSR833, Wildfires in Western Greece region, Greece (Greece), activated 2025-08-12. AOIs: 01 Agios Stefanos, 02 Sichaina.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR833_AOI01_DEL_PRODUCT_v2.zip`, `EMSR833_AOI02_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 4; `areaOfInterestA` 2
- `product_type`: `DEL` 6
- `obj_type`: `Image Footprint` 4; `<null>` 2
- `or_src_name`: `<null>` 2; `WorldView-2` 1; `Sentinel-2` 1; `ESRI World Imagery` 1; `SPOT-6-7` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr833/emsr833-analysis-extent/emsr833-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR833](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR833' selects this activation's. Not in it: `imageFootprintA`.
