# emsr725-analysis-extent: agent guide

EMSR725, Flood in Sweden (Sweden), activated 2024-05-20. AOIs: 03 Overtornea, 04 Overkalix.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR725_AOI03_DEL_PRODUCT_v1.zip`, `EMSR725_AOI03_FEP_PRODUCT_v1.zip`, `EMSR725_AOI04_DEL_MONIT01_v1.zip`, `EMSR725_AOI04_DEL_PRODUCT_v1.zip`, `EMSR725_AOI04_FEP_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 8; `areaOfInterestA` 5
- `product_type`: `DEL` 9; `FEP` 4
- `obj_type`: `Image Footprint` 8; `<null>` 5
- `or_src_name`: `<null>` 5; `Sentinel-2` 3; `PAZ-1` 2; `Sentinel-1` 2; `TerraSAR-X` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr725/emsr725-analysis-extent/emsr725-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR725](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR725' selects this activation's. Not in it: `imageFootprintA`.
