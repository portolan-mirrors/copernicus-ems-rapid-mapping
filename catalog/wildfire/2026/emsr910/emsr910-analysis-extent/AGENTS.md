# emsr910-analysis-extent: agent guide

EMSR910, Wildfire in Achaia, Greece (Greece), activated 2026-08-01. AOIs: 01 Kamares.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR910_AOI01_DEL_PRODUCT_v1.zip`, `EMSR910_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 9; `areaOfInterestA` 2
- `product_type`: `GRA` 8; `DEL` 3
- `obj_type`: `Not Analysed - No data` 5; `Image Footprint` 4; `<null>` 2
- `or_src_name`: `Legion` 6; `Sentinel-2` 2; `<null>` 2; `ESRI World Imagery` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr910/emsr910-analysis-extent/emsr910-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR910](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR910' selects this activation's. Not in it: `imageFootprintA`.
