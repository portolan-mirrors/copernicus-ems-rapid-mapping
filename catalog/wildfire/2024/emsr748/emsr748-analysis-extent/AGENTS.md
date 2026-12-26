# emsr748-analysis-extent: agent guide

EMSR748, Wildfire in Central Madeira, Portugal (Portugal), activated 2024-08-18. AOIs: 01 Central Madeira.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR748_AOI01_DEL_MONIT01_v1.zip`, `EMSR748_AOI01_DEL_MONIT02_v1.zip`, `EMSR748_AOI01_DEL_MONIT03_v1.zip`, `EMSR748_AOI01_DEL_MONIT04_v1.zip`, `EMSR748_AOI01_DEL_MONIT05_v1.zip`, `EMSR748_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 148; `areaOfInterestA` 6
- `product_type`: `DEL` 154
- `obj_type`: `Not Analysed` 127; `Image Footprint` 12; `Not Analysed - No data` 9; `<null>` 6
- `or_src_name`: `Pleiades-1A-1B` 53; `GeoEye-1` 50; `WorldView-3` 39; `SPOT-6-7` 6; `<null>` 6

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr748/emsr748-analysis-extent/emsr748-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR748](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR748' selects this activation's. Not in it: `imageFootprintA`.
