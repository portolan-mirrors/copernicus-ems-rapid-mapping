# emsr767-analysis-extent: agent guide

EMSR767, Wildfire in Corinthia, Greece (Greece), activated 2024-09-29. AOIs: 01 Rozena.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR767_AOI01_DEL_MONIT01_v1.zip`, `EMSR767_AOI01_DEL_MONIT02_v1.zip`, `EMSR767_AOI01_DEL_MONIT03_v1.zip`, `EMSR767_AOI01_DEL_PRODUCT_v1.zip`, `EMSR767_AOI01_FEP_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 90; `areaOfInterestA` 5
- `product_type`: `DEL` 89; `FEP` 6
- `obj_type`: `Not Analysed` 76; `Image Footprint` 9; `<null>` 5; `Not Analysed - No data` 5
- `or_src_name`: `GeoEye-1` 67; `Not Applicable` 8; `SPOT-6-7` 6; `<null>` 5; `Sentinel-2` 5; `Pleiades-1A-1B` 4

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr767/emsr767-analysis-extent/emsr767-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR767](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR767' selects this activation's. Not in it: `imageFootprintA`.
