# emsr671-analysis-extent: agent guide

EMSR671, Wildfire in La Palma, Spain (Spain), activated 2023-07-15. AOIs: 01 Puntagorda.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR671_AOI01_DEL_MONIT01_v2.zip`, `EMSR671_AOI01_DEL_PRODUCT_v2.zip`, `EMSR671_AOI01_FEP_PRODUCT_v1.zip`, `EMSR671_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 22; `areaOfInterestA` 4
- `product_type`: `DEL` 19; `GRA` 5; `FEP` 2
- `obj_type`: `Not Analysed` 15; `Image Footprint` 7; `<null>` 4
- `or_src_name`: `Pleiades-1A-1B` 18; `<null>` 4; `Sentinel-2` 2; `Sentinel-3` 1; `ESRI World Imagery` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr671/emsr671-analysis-extent/emsr671-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR671](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR671' selects this activation's. Not in it: `imageFootprintA`.
