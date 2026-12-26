# emsr690-analysis-extent: agent guide

EMSR690, Wildfire in North Attica, Greece (Greece), activated 2023-08-23. AOIs: 01 Parnitha Mountain.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR690_AOI01_DEL_MONIT01_v2.zip`, `EMSR690_AOI01_DEL_MONIT02_v1.zip`, `EMSR690_AOI01_DEL_MONIT03_v1.zip`, `EMSR690_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 18; `areaOfInterestA` 4
- `product_type`: `DEL` 22
- `obj_type`: `Image Footprint` 11; `Not Analysed` 7; `<null>` 4
- `or_src_name`: `Sentinel-2` 8; `<null>` 4; `ESRI World Imagery` 4; `WorldView-2` 3; `GeoEye-1` 3

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr690/emsr690-analysis-extent/emsr690-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR690](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR690' selects this activation's. Not in it: `imageFootprintA`.
