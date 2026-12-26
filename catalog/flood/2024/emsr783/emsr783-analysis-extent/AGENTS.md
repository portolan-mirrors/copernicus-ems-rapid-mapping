# emsr783-analysis-extent: agent guide

EMSR783, Flood in Scotland, United Kingdom (United Kingdom), activated 2024-12-30. AOIs: 01 Aviemore, 03 Crieff, 04 Aberfoyle.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR783_AOI01_DEL_MONIT01_v2.zip`, `EMSR783_AOI01_DEL_MONIT02_v2.zip`, `EMSR783_AOI01_DEL_PRODUCT_v3.zip`, `EMSR783_AOI03_DEL_PRODUCT_v1.zip`, `EMSR783_AOI04_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 13; `areaOfInterestA` 5
- `product_type`: `DEL` 18
- `obj_type`: `Image Footprint` 10; `<null>` 5; `Not Analysed - No data` 3
- `or_src_name`: `<null>` 5; `Sentinel-2` 5; `Sentinel-1` 3; `RCM` 3; `PAZ-1` 2

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr783/emsr783-analysis-extent/emsr783-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR783](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR783' selects this activation's. Not in it: `imageFootprintA`.
