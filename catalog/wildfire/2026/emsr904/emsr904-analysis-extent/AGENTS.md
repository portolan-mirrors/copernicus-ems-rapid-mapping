# emsr904-analysis-extent: agent guide

EMSR904, Wildfire in Aviemore, United Kingdom (United Kingdom), activated 2026-07-24. AOIs: 01 Aviemore.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR904_AOI01_DEL_MONIT01_v1.zip`, `EMSR904_AOI01_DEL_PRODUCT_v1.zip`, `EMSR904_AOI01_FEP_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 814; `imageFootprintA` 6; `areaOfInterestA` 3
- `product_type`: `FEP` 434; `DEL` 389
- `obj_type`: `Not Analysed` 814; `Image Footprint` 6; `<null>` 3
- `or_src_name`: `Sentinel-2` 820; `<null>` 3

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr904/emsr904-analysis-extent/emsr904-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR904](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR904' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
