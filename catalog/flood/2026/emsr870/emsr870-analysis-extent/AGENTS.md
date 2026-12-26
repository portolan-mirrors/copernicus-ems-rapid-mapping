# emsr870-analysis-extent: agent guide

EMSR870, Flood in Ecuador (Ecuador), activated 2026-03-11. AOIs: 05 La Selva, 08 Montalvo, 10 Pedro Carbo, 13 Babahoyo.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR870_AOI05_DEL_MONIT01_v1.zip`, `EMSR870_AOI05_DEL_PRODUCT_v1.zip`, `EMSR870_AOI08_DEL_MONIT01_v1.zip`, `EMSR870_AOI08_DEL_PRODUCT_v2.zip`, `EMSR870_AOI10_DEL_MONIT01_v1.zip`, `EMSR870_AOI10_DEL_PRODUCT_v1.zip`, `EMSR870_AOI13_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 15; `areaOfInterestA` 7
- `product_type`: `DEL` 19; `GRA` 3
- `obj_type`: `Image Footprint` 15; `<null>` 7
- `or_src_name`: `<null>` 7; `Sentinel-1` 7; `Sentinel-2` 4; `ESRI World Imagery` 2; `Legion` 1; `Pleiades-1A-1B` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr870/emsr870-analysis-extent/emsr870-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR870](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR870' selects this activation's. Not in it: `imageFootprintA`.
