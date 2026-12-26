# emsr828-analysis-extent: agent guide

EMSR828, Wildfire in Attica, Greece (Greece), activated 2025-08-08. AOIs: 01 Keratea.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR828_AOI01_DEL_MONIT01_v1.zip`, `EMSR828_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 7; `areaOfInterestA` 2
- `product_type`: `DEL` 9
- `obj_type`: `Image Footprint` 4; `Not Analysed - No data` 3; `<null>` 2
- `or_src_name`: `Legion` 3; `Sentinel-2` 2; `GeoSat-2` 2; `<null>` 2

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr828/emsr828-analysis-extent/emsr828-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR828](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR828' selects this activation's. Not in it: `imageFootprintA`.
