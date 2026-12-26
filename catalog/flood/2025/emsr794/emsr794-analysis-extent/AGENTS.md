# emsr794-analysis-extent: agent guide

EMSR794, Flood in Madrid, Toledo and Guadalajara Provinces, Spain (Spain), activated 2025-03-12. AOIs: 01 Talavera de la Reina, 02 Guadalajara.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR794_AOI01_DEL_PRODUCT_v1.zip`, `EMSR794_AOI01_FEP_PRODUCT_v1.zip`, `EMSR794_AOI02_DEL_MONIT01_v1.zip`, `EMSR794_AOI02_DEL_PRODUCT_v1.zip`, `EMSR794_AOI02_FEP_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 17; `areaOfInterestA` 5
- `product_type`: `DEL` 16; `FEP` 6
- `obj_type`: `Image Footprint` 14; `<null>` 5; `Not Analysed - No data` 3
- `or_src_name`: `<null>` 5; `WorldView-3` 4; `Sentinel-1` 3; `PAZ-1` 2; `ESRI World Imagery` 2; `Not Applicable` 2; `Pleiades Neo` 2; `Sentinel-2` 1; `ICEYE` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr794/emsr794-analysis-extent/emsr794-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR794](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR794' selects this activation's. Not in it: `imageFootprintA`.
