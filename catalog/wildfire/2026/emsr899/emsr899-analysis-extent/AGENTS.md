# emsr899-analysis-extent: agent guide

EMSR899, Wildfire in Saumos, France (France), activated 2026-07-22. AOIs: 01 Le Porge.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR899_AOI01_DEL_MONIT01_v2.zip`, `EMSR899_AOI01_DEL_MONIT02_v1.zip`, `EMSR899_AOI01_DEL_PRODUCT_v1.zip`, `EMSR899_AOI01_GRA_MONIT01_v2.zip`, `EMSR899_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 2,362; `imageFootprintA` 12; `areaOfInterestA` 5
- `product_type`: `DEL` 2,130; `GRA` 249
- `obj_type`: `Not Analysed` 2,362; `Image Footprint` 11; `<null>` 5; `Not Analysed - No data` 1
- `or_src_name`: `Not Applicable` 2,090; `Legion` 278; `<null>` 6; `Sentinel-2` 4; `ESRI World Imagery` 1

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr899/emsr899-analysis-extent/emsr899-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR899](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR899' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
