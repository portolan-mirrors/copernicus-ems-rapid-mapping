# emsr890-analysis-extent: agent guide

EMSR890, Wildfire in Diois, France (France), activated 2026-07-07. AOIs: 01 Die.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR890_AOI01_DEL_MONIT01_v1.zip`, `EMSR890_AOI01_DEL_MONIT02_v1.zip`, `EMSR890_AOI01_DEL_MONIT03_v2.zip`, `EMSR890_AOI01_DEL_PRODUCT_v2.zip`, `EMSR890_AOI01_FEP_PRODUCT_v2.zip`, `EMSR890_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 661; `imageFootprintA` 11; `areaOfInterestA` 6
- `product_type`: `DEL` 672; `FEP` 3; `GRA` 3
- `obj_type`: `Not Analysed` 661; `Image Footprint` 11; `<null>` 6
- `or_src_name`: `Sentinel-2` 367; `GeoSat-2` 269; `Legion` 35; `<null>` 6; `ESRI World Imagery` 1

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr890/emsr890-analysis-extent/emsr890-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR890](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR890' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
