# emsr843-analysis-extent: agent guide

EMSR843, Flood in Italy (Italy), activated 2025-09-22. AOIs: 01 Seveso, 02 Blevio.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR843_AOI01_DEL_MONIT01_v3.zip`, `EMSR843_AOI01_DEL_PRODUCT_v2.zip`, `EMSR843_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 79; `imageFootprintA` 6; `areaOfInterestA` 3
- `product_type`: `DEL` 85; `GRA` 3
- `obj_type`: `Not Analysed` 79; `Image Footprint` 6; `<null>` 3
- `or_src_name`: `SPOT-6-7` 71; `WorldView-2` 10; `<null>` 3; `ESRI World Imagery` 3; `GeoEye-1` 1

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr843/emsr843-analysis-extent/emsr843-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR843](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR843' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
