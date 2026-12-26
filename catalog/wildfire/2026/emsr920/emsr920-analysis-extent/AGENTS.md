# emsr920-analysis-extent: agent guide

EMSR920, Wildfire in Huertgen Forest, Germany and Belgium (Germany, Belgium), activated 2026-08-14. AOIs: 01 Huertgen Forest, 02 Langenfeld, 03 Hautes - Fagnes.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR920_AOI01_DEL_PRODUCT_v2.zip`, `EMSR920_AOI01_GRA_PRODUCT_v1.zip`, `EMSR920_AOI02_DEL_MONIT01_v1.zip`, `EMSR920_AOI02_DEL_PRODUCT_v1.zip`, `EMSR920_AOI03_DEL_MONIT01_v1.zip`, `EMSR920_AOI03_DEL_MONIT02_v1.zip`, `EMSR920_AOI03_DEL_MONIT03_v1.zip`, `EMSR920_AOI03_DEL_MONIT04_v1.zip`, `EMSR920_AOI03_DEL_MONIT05_v1.zip`, `EMSR920_AOI03_DEL_PRODUCT_v1.zip`, `EMSR920_AOI03_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 263; `imageFootprintA` 26; `areaOfInterestA` 11
- `product_type`: `DEL` 290; `GRA` 10
- `obj_type`: `Not Analysed` 263; `Image Footprint` 22; `<null>` 11; `Not Analysed - No data` 4
- `or_src_name`: `SPOT-6-7` 138; `Sentinel-2` 134; `<null>` 20; `GeoSat-2` 4; `Pleiades-1A-1B` 3; `WorldView-3` 1

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr920/emsr920-analysis-extent/emsr920-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR920](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR920' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
