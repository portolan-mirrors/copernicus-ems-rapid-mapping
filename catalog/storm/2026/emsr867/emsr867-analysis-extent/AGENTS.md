# emsr867-analysis-extent: agent guide

EMSR867, Tropical Cyclone GEZANI-26 in Madagascar (Madagascar), activated 2026-02-11. AOIs: 01 Toamasina, 02 Mahavelona, 03 Ambatondrazaka, 04 Antananarivo, 07 Toamasina North West, 08 Toamasina South West.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR867_AOI01_GRA_MONIT01_v1.zip`, `EMSR867_AOI01_GRA_PRODUCT_v3.zip`, `EMSR867_AOI02_GRA_PRODUCT_v2.zip`, `EMSR867_AOI03_GRA_MONIT01_v1.zip`, `EMSR867_AOI03_GRA_PRODUCT_v2.zip`, `EMSR867_AOI04_GRA_PRODUCT_v2.zip`, `EMSR867_AOI07_GRA_PRODUCT_v1.zip`, `EMSR867_AOI08_GRA_MONIT01_v1.zip`, `EMSR867_AOI08_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 100; `imageFootprintA` 19; `areaOfInterestA` 9
- `product_type`: `GRA` 128
- `obj_type`: `Not Analysed` 100; `Image Footprint` 19; `<null>` 9
- `or_src_name`: `Pleiades-1A-1B` 64; `Legion` 34; `WorldView-3` 11; `<null>` 9; `Pleiades Neo` 7; `ESRI World Imagery` 2; `Not Applicable` 1

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2026/emsr867/emsr867-analysis-extent/emsr867-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR867](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR867' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
