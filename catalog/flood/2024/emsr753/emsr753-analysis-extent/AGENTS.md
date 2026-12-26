# emsr753-analysis-extent: agent guide

EMSR753, Flood in Borno, Nigeria (Nigeria), activated 2024-09-10. AOIs: 01 Maiduguri.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR753_AOI01_GRA_MONIT01_v1.zip`, `EMSR753_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 84; `areaOfInterestA` 2
- `product_type`: `GRA` 86
- `obj_type`: `Not Analysed` 77; `Image Footprint` 5; `Not Analysed - No data` 2; `<null>` 2
- `or_src_name`: `GeoEye-1` 52; `Pleiades-1A-1B` 23; `Not Applicable` 8; `<null>` 2; `ESRI World Imagery` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr753/emsr753-analysis-extent/emsr753-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR753](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR753' selects this activation's. Not in it: `imageFootprintA`.
