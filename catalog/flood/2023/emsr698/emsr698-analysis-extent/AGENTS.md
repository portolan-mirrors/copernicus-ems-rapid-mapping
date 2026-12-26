# emsr698-analysis-extent: agent guide

EMSR698, Flood in Scotland, United Kingdom (United Kingdom), activated 2023-10-07. AOIs: 01 River Spey, 02 River Tay, 03 Kelvin-Teith.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR698_AOI01_DEL_MONIT01_v3.zip`, `EMSR698_AOI01_DEL_PRODUCT_v5.zip`, `EMSR698_AOI02_DEL_MONIT01_v4.zip`, `EMSR698_AOI02_DEL_PRODUCT_v3.zip`, `EMSR698_AOI03_DEL_PRODUCT_v3.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 11; `areaOfInterestA` 5
- `product_type`: `DEL` 16
- `obj_type`: `Image Footprint` 11; `<null>` 5
- `or_src_name`: `Sentinel-2` 6; `<null>` 5; `Sentinel-1` 5

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr698/emsr698-analysis-extent/emsr698-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR698](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR698' selects this activation's. Not in it: `imageFootprintA`.
