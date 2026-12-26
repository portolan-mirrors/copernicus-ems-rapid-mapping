# emsr736-analysis-extent: agent guide

EMSR736, Wildfire in Gjirokastra and Vlora, Albania (Albania), activated 2024-07-10. AOIs: 01 Frashtan.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR736_AOI01_DEL_MONIT01_v1.zip`, `EMSR736_AOI01_DEL_MONIT02_v3.zip`, `EMSR736_AOI01_DEL_PRODUCT_v2.zip`, `EMSR736_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 26; `areaOfInterestA` 4
- `product_type`: `DEL` 27; `GRA` 3
- `obj_type`: `Not Analysed` 16; `Image Footprint` 9; `<null>` 4; `Not Analysed - No data` 1
- `or_src_name`: `Sentinel-2` 19; `<null>` 4; `WorldView-2` 3; `Pleiades-1A-1B` 3; `SPOT-6-7` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr736/emsr736-analysis-extent/emsr736-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR736](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR736' selects this activation's. Not in it: `imageFootprintA`.
