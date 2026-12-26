# emsr749-analysis-extent: agent guide

EMSR749, Wildfire in Kavala, Greece (Greece), activated 2024-08-24. AOIs: 01 Paggaio.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR749_AOI01_DEL_MONIT01_v1.zip`, `EMSR749_AOI01_DEL_MONIT02_v1.zip`, `EMSR749_AOI01_DEL_MONIT03_v1.zip`, `EMSR749_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 144; `areaOfInterestA` 4
- `product_type`: `DEL` 148
- `obj_type`: `Not Analysed` 135; `Image Footprint` 8; `<null>` 4; `Not Analysed - No data` 1
- `or_src_name`: `GeoEye-1` 81; `WorldView-3` 40; `Pleiades-1A-1B` 19; `<null>` 4; `Sentinel-2` 4

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr749/emsr749-analysis-extent/emsr749-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR749](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR749' selects this activation's. Not in it: `imageFootprintA`.
