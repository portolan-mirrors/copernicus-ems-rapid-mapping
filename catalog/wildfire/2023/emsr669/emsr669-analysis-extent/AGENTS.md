# emsr669-analysis-extent: agent guide

EMSR669, Wildfire in Germany (Germany), activated 2023-06-12. AOIs: 01 Vielank.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR669_AOI01_DEL_PRODUCT_v2.zip`, `EMSR669_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 8; `areaOfInterestA` 2
- `product_type`: `DEL` 7; `GRA` 3
- `obj_type`: `Not Analysed` 4; `Image Footprint` 4; `<null>` 2
- `or_src_name`: `Pleiades-1A-1B` 6; `<null>` 2; `Sentinel-2` 2

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr669/emsr669-analysis-extent/emsr669-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR669](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR669' selects this activation's. Not in it: `imageFootprintA`.
