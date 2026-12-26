# emsr810-analysis-extent: agent guide

EMSR810, Wildfire in Saxony, Germany (Germany), activated 2025-07-03. AOIs: 01 Zeithain.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR810_AOI01_DEL_MONIT01_v1.zip`, `EMSR810_AOI01_DEL_MONIT02_v1.zip`, `EMSR810_AOI01_DEL_PRODUCT_v1.zip`, `EMSR810_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 66; `imageFootprintA` 12; `areaOfInterestA` 4
- `product_type`: `DEL` 78; `GRA` 4
- `obj_type`: `Not Analysed` 66; `Image Footprint` 12; `<null>` 4
- `or_src_name`: `Pleiades Neo` 66; `Pleiades-1A-1B` 6; `<null>` 4; `ESRI World Imagery` 4; `Legion` 2

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr810/emsr810-analysis-extent/emsr810-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR810](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR810' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
