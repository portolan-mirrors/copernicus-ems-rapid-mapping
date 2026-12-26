# emsr795-analysis-extent: agent guide

EMSR795, Flood in Italy (Italy), activated 2025-03-14. AOIs: 02 Sesto Fiorentino, 06 Montelupo.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR795_AOI02_DEL_PRODUCT_v2.zip`, `EMSR795_AOI02_GRA_PRODUCT_v1.zip`, `EMSR795_AOI06_DEL_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 6; `areaOfInterestA` 3
- `product_type`: `DEL` 6; `GRA` 3
- `obj_type`: `Image Footprint` 6; `<null>` 3
- `or_src_name`: `<null>` 3; `Sentinel-1` 2; `ESRI World Imagery` 2; `Pleiades-1A-1B` 1; `Sentinel-2` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr795/emsr795-analysis-extent/emsr795-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR795](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR795' selects this activation's. Not in it: `imageFootprintA`.
