# emsr936-analysis-extent: agent guide

EMSR936, Flood in Ecuador (Ecuador), activated 2026-11-16. AOIs: 01 Milagro.

Layers `imageFootprintA`, `areaOfInterestA`, `notAnalysedA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR936_AOI01_DEL_MONIT01_v1.zip`, `EMSR936_AOI01_DEL_PRODUCT_v1.zip`, `EMSR936_AOI01_FEP_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 5; `areaOfInterestA` 3; `notAnalysedA` 1
- `product_type`: `DEL` 7; `FEP` 2
- `obj_type`: `Image Footprint` 5; `<null>` 3; `Not Analysed - No data` 1
- `or_src_name`: `<null>` 3; `Sentinel-2` 2; `TerraSAR-X` 2; `Sentinel-1` 2

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr936/emsr936-analysis-extent/emsr936-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR936](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR936' selects this activation's. Not in it: `imageFootprintA`, `notAnalysedA`.
