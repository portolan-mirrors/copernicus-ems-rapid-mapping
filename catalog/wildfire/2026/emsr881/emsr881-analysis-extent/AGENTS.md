# emsr881-analysis-extent: agent guide

EMSR881, Forest fire in Huelva, Spain (Spain), activated 2026-06-10. AOIs: 01 Gibraleon.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR881_AOI01_DEL_PRODUCT_v1.zip`, `EMSR881_AOI01_FEP_PRODUCT_v1.zip`, `EMSR881_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 6; `areaOfInterestA` 3
- `product_type`: `GRA` 4; `DEL` 3; `FEP` 2
- `obj_type`: `Image Footprint` 5; `<null>` 3; `Not Analysed - No data` 1
- `or_src_name`: `<null>` 3; `Sentinel-2` 2; `ESRI World Imagery` 2; `Legion` 2

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr881/emsr881-analysis-extent/emsr881-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR881](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR881' selects this activation's. Not in it: `imageFootprintA`.
