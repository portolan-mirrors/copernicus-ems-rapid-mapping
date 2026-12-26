# emsr750-analysis-extent: agent guide

EMSR750, Flood in Sudan (Sudan), activated 2024-08-27. AOIs: 01 Arbaat Dam, 02 Khor Maluqirm, 03 Eshnik District, 05 Port Sudan.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR750_AOI01_GRA_PRODUCT_v1.zip`, `EMSR750_AOI02_GRA_MONIT01_v1.zip`, `EMSR750_AOI02_GRA_PRODUCT_v1.zip`, `EMSR750_AOI03_GRA_PRODUCT_v1.zip`, `EMSR750_AOI05_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 81; `areaOfInterestA` 5
- `product_type`: `GRA` 86
- `obj_type`: `Not Analysed` 71; `Image Footprint` 10; `<null>` 5
- `or_src_name`: `Pleiades-1A-1B` 78; `<null>` 5; `ESRI World Imagery` 2; `WorldView-3` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr750/emsr750-analysis-extent/emsr750-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR750](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR750' selects this activation's. Not in it: `imageFootprintA`.
