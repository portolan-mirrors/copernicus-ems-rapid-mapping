# emsr821-analysis-extent: agent guide

EMSR821, Wildfire in Peloponnese, Greece (Greece), activated 2025-07-26. AOIs: 01 Aetos.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR821_AOI01_DEL_MONIT01_v1.zip`, `EMSR821_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 6; `areaOfInterestA` 2
- `product_type`: `DEL` 8
- `obj_type`: `Image Footprint` 4; `Not Analysed - No data` 2; `<null>` 2
- `or_src_name`: `Sentinel-2` 2; `Not Applicable` 2; `<null>` 2; `GeoEye-1` 1; `WorldView-2` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr821/emsr821-analysis-extent/emsr821-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR821](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR821' selects this activation's. Not in it: `imageFootprintA`.
