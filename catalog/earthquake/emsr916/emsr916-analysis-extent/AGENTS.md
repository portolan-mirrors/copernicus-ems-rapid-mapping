# emsr916-analysis-extent: agent guide

EMSR916, Earthquake in Colombia (Colombia), activated 2026-08-10. AOIs: 01 Northern Cali, 02 Pereira, 03 Cali Center, 04 Quibdo Centre, 05 Istmina, 06 Buenaventura.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR916_AOI01_GRA_PRODUCT_v2.zip`, `EMSR916_AOI02_GRA_PRODUCT_v1.zip`, `EMSR916_AOI03_GRA_PRODUCT_v1.zip`, `EMSR916_AOI04_GRA_PRODUCT_v1.zip`, `EMSR916_AOI05_GRA_PRODUCT_v1.zip`, `EMSR916_AOI06_GRA_MONIT01_v2.zip`, `EMSR916_AOI06_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 92; `imageFootprintA` 20; `areaOfInterestA` 7
- `product_type`: `GRA` 119
- `obj_type`: `Not Analysed` 92; `Image Footprint` 19; `<null>` 7; `Not Analysed - No data` 1
- `or_src_name`: `Pleiades Neo` 58; `Not Applicable` 45; `<null>` 7; `Pleiades-1A-1B` 6; `ESRI World Imagery` 2; `SkySat` 1

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr916/emsr916-analysis-extent/emsr916-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR916](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../combined/areas-of-interest/README.md); `activation` = 'EMSR916' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
