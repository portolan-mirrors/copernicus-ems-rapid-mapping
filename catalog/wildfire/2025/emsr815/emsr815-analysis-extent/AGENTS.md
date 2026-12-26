# emsr815-analysis-extent: agent guide

EMSR815, Wildfire in Peloponnese, Greece (Greece), activated 2025-07-22. AOIs: 01 Kastania.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR815_AOI01_DEL_MONIT01_v1.zip`, `EMSR815_AOI01_DEL_MONIT02_v1.zip`, `EMSR815_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 6; `areaOfInterestA` 3
- `product_type`: `DEL` 9
- `obj_type`: `Image Footprint` 6; `<null>` 3
- `or_src_name`: `<null>` 3; `Sentinel-2` 3; `Pleiades-1A-1B` 1; `SPOT-6-7` 1; `WorldView-3` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr815/emsr815-analysis-extent/emsr815-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR815](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR815' selects this activation's. Not in it: `imageFootprintA`.
