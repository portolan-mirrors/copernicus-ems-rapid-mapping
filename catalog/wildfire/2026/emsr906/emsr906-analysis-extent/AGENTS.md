# emsr906-analysis-extent: agent guide

EMSR906, Wildfires in Province of Leon, Spain (Spain), activated 2026-07-27. AOIs: 01 Castropodame, 02 Murias-de-Ponjos.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR906_AOI01_GRA_PRODUCT_v1.zip`, `EMSR906_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 5; `areaOfInterestA` 2
- `product_type`: `GRA` 7
- `obj_type`: `Image Footprint` 5; `<null>` 2
- `or_src_name`: `<null>` 2; `WorldView-2` 1; `SPOT-6-7` 1; `Sentinel-2` 1; `Pleiades Neo` 1; `Legion` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr906/emsr906-analysis-extent/emsr906-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR906](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR906' selects this activation's. Not in it: `imageFootprintA`.
