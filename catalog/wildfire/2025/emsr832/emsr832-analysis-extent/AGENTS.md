# emsr832-analysis-extent: agent guide

EMSR832, Wildfires in Zakynthos island, Greece. (Greece), activated 2025-08-12. AOIs: 01 Zakynthos Island.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR832_AOI01_DEL_MONIT01_v1.zip`, `EMSR832_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 8; `areaOfInterestA` 2
- `product_type`: `DEL` 10
- `obj_type`: `Image Footprint` 4; `Not Analysed - No data` 4; `<null>` 2
- `or_src_name`: `GeoSat-2` 6; `Sentinel-2` 2; `<null>` 2

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr832/emsr832-analysis-extent/emsr832-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR832](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR832' selects this activation's. Not in it: `imageFootprintA`.
