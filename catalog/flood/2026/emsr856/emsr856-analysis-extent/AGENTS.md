# emsr856-analysis-extent: agent guide

EMSR856, Flood in  Albania and Montenegro (Albania, Montenegro), activated 2026-01-09. AOIs: 01 Velipoje, 02 Spiten, 03 Balldren, 04 Fusje-Mamurrass, 05 Durres, 06 Bishan, 07 Skadar Lake, 08 Seman River, 09 Durres City, 10 Sukth, 11 Buna River South, 12 Buna River North, 13 Golubovci.

Layers `imageFootprintA`, `areaOfInterestA`, `notAnalysedA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR856_AOI01_DEL_MONIT01_v2.zip`, `EMSR856_AOI01_DEL_PRODUCT_v2.zip`, `EMSR856_AOI02_DEL_PRODUCT_v2.zip`, `EMSR856_AOI03_DEL_MONIT01_v2.zip`, `EMSR856_AOI03_DEL_PRODUCT_v1.zip`, `EMSR856_AOI03_GRA_PRODUCT_v1.zip`, `EMSR856_AOI04_DEL_PRODUCT_v1.zip`, `EMSR856_AOI04_GRA_PRODUCT_v1.zip`, `EMSR856_AOI05_DEL_PRODUCT_v2.zip`, `EMSR856_AOI06_DEL_PRODUCT_v2.zip`, `EMSR856_AOI06_GRA_PRODUCT_v1.zip`, `EMSR856_AOI07_DEL_MONIT01_v1.zip`, `EMSR856_AOI07_DEL_PRODUCT_v1.zip`, `EMSR856_AOI08_DEL_PRODUCT_v2.zip`, `EMSR856_AOI09_GRA_PRODUCT_v1.zip`, `EMSR856_AOI10_GRA_PRODUCT_v1.zip`, `EMSR856_AOI11_GRA_PRODUCT_v1.zip`, `EMSR856_AOI12_GRA_PRODUCT_v1.zip`, `EMSR856_AOI13_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 42; `areaOfInterestA` 19; `notAnalysedA` 1
- `product_type`: `DEL` 34; `GRA` 28
- `obj_type`: `Image Footprint` 38; `<null>` 19; `Not Analysed - No data` 4; `Not Analysed` 1
- `or_src_name`: `<null>` 19; `Sentinel-2` 10; `WorldView-2` 9; `ESRI World Imagery` 9; `Sentinel-1` 8; `COSMO-SkyMed Second Generation` 4; `Pleiades-1A-1B` 2; `Legion` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr856/emsr856-analysis-extent/emsr856-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR856](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR856' selects this activation's. Not in it: `imageFootprintA`, `notAnalysedA`.
