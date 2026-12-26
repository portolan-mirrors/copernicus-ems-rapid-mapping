# emsr673-analysis-extent: agent guide

EMSR673, Wildfire in western Attica, Greece (Greece), activated 2023-07-18. AOIs: 01 Panakto.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR673_AOI01_DEL_MONIT01_v1.zip`, `EMSR673_AOI01_DEL_PRODUCT_v1.zip`, `EMSR673_AOI01_FEP_PRODUCT_v1.zip`, `EMSR673_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 17; `areaOfInterestA` 4
- `product_type`: `DEL` 16; `GRA` 3; `FEP` 2
- `obj_type`: `Not Analysed` 9; `Image Footprint` 7; `<null>` 4; `Not Analysed - No data` 1
- `or_src_name`: `Pleiades-1A-1B` 12; `<null>` 4; `Sentinel-2` 2; `Sentinel-3` 1; `ESRI World Imagery` 1; `WorldView-2` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr673/emsr673-analysis-extent/emsr673-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR673](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR673' selects this activation's. Not in it: `imageFootprintA`.
