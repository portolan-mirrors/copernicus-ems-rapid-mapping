# emsr886-analysis-extent: agent guide

EMSR886, Wildfire in Rhineland-Palatinate, Germany (Germany), activated 2026-06-27. AOIs: 01 Bad Kreuznach.

Layers `imageFootprintA`, `areaOfInterestA`, `notAnalysedA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR886_AOI01_DEL_MONIT01_v1.zip`, `EMSR886_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 4; `areaOfInterestA` 2; `notAnalysedA` 1
- `product_type`: `DEL` 7
- `obj_type`: `Image Footprint` 4; `<null>` 2; `Not Analysed` 1
- `or_src_name`: `Legion` 3; `<null>` 2; `Sentinel-2` 2

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr886/emsr886-analysis-extent/emsr886-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR886](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR886' selects this activation's. Not in it: `imageFootprintA`, `notAnalysedA`.
