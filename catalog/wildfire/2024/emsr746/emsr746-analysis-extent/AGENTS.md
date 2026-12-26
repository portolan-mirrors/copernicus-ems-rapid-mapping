# emsr746-analysis-extent: agent guide

EMSR746, Wildfire in Attica region, Greece (Greece), activated 2024-08-12. AOIs: 01 Varnavas.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR746_AOI01_DEL_MONIT01_v1.zip`, `EMSR746_AOI01_DEL_MONIT02_v1.zip`, `EMSR746_AOI01_DEL_PRODUCT_v1.zip`, `EMSR746_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 10; `areaOfInterestA` 4
- `product_type`: `DEL` 9; `GRA` 5
- `obj_type`: `Image Footprint` 10; `<null>` 4
- `or_src_name`: `Sentinel-2` 5; `<null>` 4; `WorldView-2` 2; `Pleiades-1A-1B` 2; `GeoEye-1` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr746/emsr746-analysis-extent/emsr746-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR746](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR746' selects this activation's. Not in it: `imageFootprintA`.
