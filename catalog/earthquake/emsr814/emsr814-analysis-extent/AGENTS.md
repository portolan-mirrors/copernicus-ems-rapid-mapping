# emsr814-analysis-extent: agent guide

EMSR814, Earthquake in Guatemala (Guatemala), activated 2025-07-09. AOIs: 03 Santa maria de Jesus, 11 Amatitlan, 12 Palin, 14 Volcan de Agua, 15 Santa maria de Jesus East.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR814_AOI03_GRA_PRODUCT_v1.zip`, `EMSR814_AOI11_GRA_MONIT02_v1.zip`, `EMSR814_AOI12_GRA_MONIT01_v1.zip`, `EMSR814_AOI12_GRA_MONIT02_v1.zip`, `EMSR814_AOI12_GRA_PRODUCT_v2.zip`, `EMSR814_AOI14_GRA_PRODUCT_v1.zip`, `EMSR814_AOI15_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 41; `imageFootprintA` 25; `areaOfInterestA` 7
- `product_type`: `GRA` 73
- `obj_type`: `Not Analysed` 41; `Image Footprint` 23; `<null>` 7; `Not Analysed - No data` 2
- `or_src_name`: `Pleiades Neo` 46; `WorldView-2` 11; `<null>` 7; `Pleiades-1A-1B` 7; `ESRI World Imagery` 2

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr814/emsr814-analysis-extent/emsr814-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR814](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../combined/areas-of-interest/README.md); `activation` = 'EMSR814' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
