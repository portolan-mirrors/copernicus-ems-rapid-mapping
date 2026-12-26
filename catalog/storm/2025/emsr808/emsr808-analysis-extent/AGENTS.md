# emsr808-analysis-extent: agent guide

EMSR808, Storm in Gironde Coast, France (France), activated 2025-06-27. AOIs: 01 Lacanau, 03 Carcans, 04 Sainte Helene, 05 Le Porge, 07 Gujan Mestras.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR808_AOI01_DEL_PRODUCT_v1.zip`, `EMSR808_AOI03_GRA_PRODUCT_v1.zip`, `EMSR808_AOI04_GRA_PRODUCT_v1.zip`, `EMSR808_AOI05_GRA_PRODUCT_v1.zip`, `EMSR808_AOI07_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 14; `areaOfInterestA` 5
- `product_type`: `GRA` 15; `DEL` 4
- `obj_type`: `Image Footprint` 14; `<null>` 5
- `or_src_name`: `<null>` 5; `Pleiades Neo` 3; `SPOT-6-7` 3; `Pleiades-1A-1B` 2; `ESRI World Imagery` 2; `GeoEye-1` 1; `WorldView-2` 1; `Legion` 1; `WorldView-3` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2025/emsr808/emsr808-analysis-extent/emsr808-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR808](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR808' selects this activation's. Not in it: `imageFootprintA`.
