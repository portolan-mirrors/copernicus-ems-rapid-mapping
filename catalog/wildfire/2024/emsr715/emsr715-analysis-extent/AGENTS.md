# emsr715-analysis-extent: agent guide

EMSR715, Wildfire in Valparaiso region, Chile (Chile), activated 2024-02-04. AOIs: 01 Valparaiso, 02 Santa Cruz, 03 Malalcahuello.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR715_AOI01_DEL_PRODUCT_v2.zip`, `EMSR715_AOI01_FEP_PRODUCT_v1.zip`, `EMSR715_AOI01_GRA_PRODUCT_v3.zip`, `EMSR715_AOI02_DEL_PRODUCT_v2.zip`, `EMSR715_AOI02_FEP_PRODUCT_v1.zip`, `EMSR715_AOI02_GRA_PRODUCT_v2.zip`, `EMSR715_AOI03_FEP_PRODUCT_v2.zip`, `EMSR715_AOI03_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 459; `areaOfInterestA` 8
- `product_type`: `GRA` 439; `DEL` 16; `FEP` 12
- `obj_type`: `Not Analysed` 439; `Image Footprint` 16; `<null>` 8; `Not Analysed - No data` 4
- `or_src_name`: `Sentinel-2` 435; `WorldView-2` 16; `<null>` 8; `SPOT-6-7` 4; `Sentinel-3` 3; `ESRI World Imagery` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr715/emsr715-analysis-extent/emsr715-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR715](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR715' selects this activation's. Not in it: `imageFootprintA`.
