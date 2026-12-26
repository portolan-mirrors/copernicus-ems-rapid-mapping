# emsr726-analysis-extent: agent guide

EMSR726, Forest Fires in Toledo District, Belize (Belize), activated 2024-05-23. AOIs: 01 Douglas da Silva, 02 San Pedro Columbia, 03 Monkey River Town, 04 Otoxha.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR726_AOI01_DEL_MONIT01_v1.zip`, `EMSR726_AOI01_DEL_MONIT02_v2.zip`, `EMSR726_AOI01_DEL_MONIT03_v1.zip`, `EMSR726_AOI01_DEL_PRODUCT_v2.zip`, `EMSR726_AOI02_DEL_MONIT01_v2.zip`, `EMSR726_AOI02_DEL_PRODUCT_v1.zip`, `EMSR726_AOI02_GRA_PRODUCT_v1.zip`, `EMSR726_AOI03_DEL_MONIT01_v2.zip`, `EMSR726_AOI03_DEL_PRODUCT_v1.zip`, `EMSR726_AOI04_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 1,791; `areaOfInterestA` 10
- `product_type`: `DEL` 1,654; `GRA` 147
- `obj_type`: `Not Analysed` 1,771; `Image Footprint` 20; `<null>` 10
- `or_src_name`: `SPOT-6-7` 809; `WorldView-2` 626; `Sentinel-2` 234; `WorldView-3` 101; `Not Applicable` 21; `<null>` 10

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr726/emsr726-analysis-extent/emsr726-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR726](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR726' selects this activation's. Not in it: `imageFootprintA`.
