# emsr685-analysis-extent: agent guide

EMSR685, Fire in Tenerife, Spain (Spain), activated 2023-08-16. AOIs: 01 Candelaria.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR685_AOI01_DEL_MONIT01_v2.zip`, `EMSR685_AOI01_DEL_MONIT02_v1.zip`, `EMSR685_AOI01_DEL_PRODUCT_v1.zip`, `EMSR685_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 33; `areaOfInterestA` 4
- `product_type`: `DEL` 19; `GRA` 18
- `obj_type`: `Not Analysed` 17; `Image Footprint` 14; `<null>` 4; `Not Analysed - No data` 2
- `or_src_name`: `GeoEye-1` 15; `WorldView-3` 10; `<null>` 4; `ESRI World Imagery` 4; `Not Applicable` 2; `Sentinel-2` 1; `Pleiades-1A-1B` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr685/emsr685-analysis-extent/emsr685-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR685](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR685' selects this activation's. Not in it: `imageFootprintA`.
