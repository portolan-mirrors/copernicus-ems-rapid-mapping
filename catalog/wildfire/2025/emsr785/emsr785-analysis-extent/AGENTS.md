# emsr785-analysis-extent: agent guide

EMSR785, Wildfire in Amsterdam Island, France (France), activated 2025-01-16. AOIs: 01 Amsterdam Island.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR785_AOI01_DEL_MONIT01_v1.zip`, `EMSR785_AOI01_DEL_MONIT02_v1.zip`, `EMSR785_AOI01_DEL_MONIT03_v1.zip`, `EMSR785_AOI01_DEL_MONIT04_v1.zip`, `EMSR785_AOI01_DEL_MONIT05_v1.zip`, `EMSR785_AOI01_DEL_MONIT06_v1.zip`, `EMSR785_AOI01_DEL_MONIT07_v1.zip`, `EMSR785_AOI01_DEL_MONIT08_v1.zip`, `EMSR785_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 3,240; `areaOfInterestA` 9
- `product_type`: `DEL` 3,249
- `obj_type`: `Not Analysed` 3,222; `Image Footprint` 18; `<null>` 9
- `or_src_name`: `Pleiades-1A-1B` 2,028; `GeoEye-1` 798; `WorldView-2` 414; `<null>` 9

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr785/emsr785-analysis-extent/emsr785-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR785](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR785' selects this activation's. Not in it: `imageFootprintA`.
