# emsr872-analysis-extent: agent guide

EMSR872, Tropical Cyclone Sinlaku in Micronesia (Micronesia), activated 2026-04-21. AOIs: 01 Parem, 02 Udot, 03 Uman, 04 Nukaf, 05 Fana Panges, 06 Romonum, 07 Weno, 08 Tonowas, 09 Fefan, 15 Ruo.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR872_AOI01_GRA_PRODUCT_v2.zip`, `EMSR872_AOI02_GRA_MONIT01_v1.zip`, `EMSR872_AOI02_GRA_PRODUCT_v1.zip`, `EMSR872_AOI03_GRA_PRODUCT_v2.zip`, `EMSR872_AOI04_GRA_PRODUCT_v1.zip`, `EMSR872_AOI05_GRA_PRODUCT_v1.zip`, `EMSR872_AOI06_GRA_PRODUCT_v2.zip`, `EMSR872_AOI07_GRA_PRODUCT_v2.zip`, `EMSR872_AOI08_GRA_PRODUCT_v3.zip`, `EMSR872_AOI09_GRA_PRODUCT_v3.zip`, `EMSR872_AOI15_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 49; `imageFootprintA` 25; `areaOfInterestA` 11
- `product_type`: `GRA` 85
- `obj_type`: `Not Analysed` 49; `Image Footprint` 23; `<null>` 11; `Not Analysed - No data` 2
- `or_src_name`: `WorldView-2` 33; `WorldView-3` 22; `<null>` 11; `Legion` 11; `Not Applicable` 8

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2026/emsr872/emsr872-analysis-extent/emsr872-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR872](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR872' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
