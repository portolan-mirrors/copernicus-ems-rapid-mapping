# emsr752-analysis-extent: agent guide

EMSR752, Wildfires in Saxony-Anhalt, Germany (Germany), activated 2024-09-07. AOIs: 01 Wernigerode, 02 Oranienbaum.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR752_AOI01_FEP_PRODUCT_v2.zip`, `EMSR752_AOI01_GRA_PRODUCT_v1.zip`, `EMSR752_AOI02_FEP_PRODUCT_v1.zip`, `EMSR752_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 35; `areaOfInterestA` 4
- `product_type`: `GRA` 35; `FEP` 4
- `obj_type`: `Not Analysed` 29; `Image Footprint` 6; `<null>` 4
- `or_src_name`: `WorldView-2` 28; `<null>` 4; `GeoEye-1` 4; `Sentinel-2` 3

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr752/emsr752-analysis-extent/emsr752-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR752](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR752' selects this activation's. Not in it: `imageFootprintA`.
