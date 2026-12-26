# emsr878-analysis-extent: agent guide

EMSR878, Wildfire in Mazovia, Poland (Poland), activated 2026-05-28. AOIs: 01 Miedzyles.

Layers `imageFootprintA`, `notAnalysedA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR878_AOI01_DEL_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 4; `notAnalysedA` 1; `areaOfInterestA` 1
- `product_type`: `DEL` 6
- `obj_type`: `Not Analysed - No data` 2; `Image Footprint` 2; `Not Analysed` 1; `<null>` 1
- `or_src_name`: `GeoSat-2` 4; `Pleiades Neo` 1; `<null>` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr878/emsr878-analysis-extent/emsr878-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR878](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR878' selects this activation's. Not in it: `imageFootprintA`, `notAnalysedA`.
