# emsr677-analysis-extent: agent guide

EMSR677, Wildfire in Corfu, Greece (Greece), activated 2023-07-24. AOIs: 01 Kerkira.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR677_AOI01_DEL_MONIT01_v1.zip`, `EMSR677_AOI01_DEL_MONIT02_v1.zip`, `EMSR677_AOI01_DEL_MONIT03_v1.zip`, `EMSR677_AOI01_DEL_PRODUCT_v1.zip`, `EMSR677_AOI01_FEP_PRODUCT_v1.zip`, `EMSR677_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 12; `areaOfInterestA` 6
- `product_type`: `DEL` 12; `GRA` 3; `FEP` 3
- `obj_type`: `Image Footprint` 12; `<null>` 6
- `or_src_name`: `<null>` 6; `ESRI World Imagery` 5; `Pleiades-1A-1B` 3; `Sentinel-2` 2; `GeoEye-1` 1; `Sentinel-3` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr677/emsr677-analysis-extent/emsr677-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR677](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR677' selects this activation's. Not in it: `imageFootprintA`.
