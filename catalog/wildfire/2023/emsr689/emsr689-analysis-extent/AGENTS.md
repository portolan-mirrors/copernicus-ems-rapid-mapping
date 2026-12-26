# emsr689-analysis-extent: agent guide

EMSR689, Wildfire in Rodopi, Greece (Greece), activated 2023-08-22. AOIs: 01 Sostis, 02 Gratini.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR689_AOI01_DEL_MONIT01_v1.zip`, `EMSR689_AOI01_DEL_MONIT02_v1.zip`, `EMSR689_AOI01_DEL_MONIT03_v1.zip`, `EMSR689_AOI01_DEL_MONIT04_v1.zip`, `EMSR689_AOI01_DEL_MONIT05_v3.zip`, `EMSR689_AOI01_DEL_PRODUCT_v1.zip`, `EMSR689_AOI02_DEL_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 67; `areaOfInterestA` 7
- `product_type`: `DEL` 74
- `obj_type`: `Not Analysed` 53; `Image Footprint` 14; `<null>` 7
- `or_src_name`: `Pleiades-1A-1B` 26; `WorldView-3` 16; `WorldView-2` 13; `Sentinel-2` 7; `<null>` 7; `GeoEye-1` 5

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr689/emsr689-analysis-extent/emsr689-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR689](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR689' selects this activation's. Not in it: `imageFootprintA`.
