# emsr747-analysis-extent: agent guide

EMSR747, Wildfire in Central Macedonia region, Greece (Greece), activated 2024-08-14. AOIs: 01 Serres.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR747_AOI01_DEL_MONIT01_v1.zip`, `EMSR747_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 12; `areaOfInterestA` 2
- `product_type`: `DEL` 14
- `obj_type`: `Not Analysed` 8; `Image Footprint` 4; `<null>` 2
- `or_src_name`: `GeoEye-1` 8; `<null>` 2; `Sentinel-2` 2; `Pleiades-1A-1B` 1; `Not Applicable` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr747/emsr747-analysis-extent/emsr747-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR747](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR747' selects this activation's. Not in it: `imageFootprintA`.
