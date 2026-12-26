# emsr884-analysis-extent: agent guide

EMSR884, Earthquake in Venezuela (Venezuela), activated 2026-06-25. AOIs: 00 Central Coastal Venezuela, 02 Caracas, 05 Santa Cruz, 06 Moron, 08 San Felipe, 12 Caraballeda.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR884_AOI00_GRM_PRODUCT_v2.zip`, `EMSR884_AOI02_GRA_MONIT01_v2.zip`, `EMSR884_AOI02_GRA_PRODUCT_v1.zip`, `EMSR884_AOI05_GRA_PRODUCT_v1.zip`, `EMSR884_AOI06_GRA_MONIT01_v2.zip`, `EMSR884_AOI06_GRA_PRODUCT_v1.zip`, `EMSR884_AOI08_GRA_MONIT01_v2.zip`, `EMSR884_AOI08_GRA_PRODUCT_v1.zip`, `EMSR884_AOI12_GRA_MONIT01_v3.zip`, `EMSR884_AOI12_GRA_MONIT02_v1.zip`, `EMSR884_AOI12_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 386; `imageFootprintA` 52; `areaOfInterestA` 10
- `product_type`: `GRM` 251; `GRA` 197
- `obj_type`: `Not Analysed` 386; `Image Footprint` 40; `Not Analysed - No data` 12; `<null>` 10
- `or_src_name`: `Not Applicable` 249; `Pleiades Neo` 70; `Legion` 69; `<null>` 42; `GeoSat-2` 7; `Sentinel-1` 4; `ESRI World Imagery` 3; `GeoEye-1` 2; `WorldView-3` 2

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr884/emsr884-analysis-extent/emsr884-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR884](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../combined/areas-of-interest/README.md); `activation` = 'EMSR884' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
