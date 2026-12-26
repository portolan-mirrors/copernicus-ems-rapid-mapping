# emsr827-analysis-extent: agent guide

EMSR827, Public Event in Bavaria, Germany (Germany), activated 2025-08-08. AOIs: 01 Sinbronn.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR827_AOI01_GRA_MONIT01_v1.zip`, `EMSR827_AOI01_GRA_MONIT02_v1.zip`, `EMSR827_AOI01_GRA_MONIT03_v1.zip`, `EMSR827_AOI01_GRA_MONIT04_v1.zip`, `EMSR827_AOI01_GRA_MONIT05_v1.zip`, `EMSR827_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 16; `imageFootprintA` 12; `areaOfInterestA` 6
- `product_type`: `GRA` 34
- `obj_type`: `Not Analysed` 16; `Image Footprint` 12; `<null>` 6
- `or_src_name`: `WorldView-2` 17; `WorldView-3` 7; `<null>` 6; `Pleiades Neo` 3; `Legion` 1

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/other/emsr827/emsr827-analysis-extent/emsr827-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR827](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../combined/areas-of-interest/README.md); `activation` = 'EMSR827' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
