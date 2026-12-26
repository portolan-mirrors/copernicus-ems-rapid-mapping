# emsr873-analysis-extent: agent guide

EMSR873, Wildfire in Tuscany, Italy (Italy), activated 2026-05-01. AOIs: 01 Pisa.

Layers `imageFootprintA`, `notAnalysedA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR873_AOI01_DEL_PRODUCT_v1.zip`, `EMSR873_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 6; `notAnalysedA` 2; `areaOfInterestA` 2
- `product_type`: `DEL` 6; `GRA` 4
- `obj_type`: `Image Footprint` 6; `Not Analysed` 2; `<null>` 2
- `or_src_name`: `Legion` 5; `WorldView-3` 2; `<null>` 2; `SPOT-6-7` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr873/emsr873-analysis-extent/emsr873-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR873](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR873' selects this activation's. Not in it: `imageFootprintA`, `notAnalysedA`.
