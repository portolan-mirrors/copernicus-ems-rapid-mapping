# emsr782-analysis-extent: agent guide

EMSR782, Earthquake in Vanuatu (Vanuatu), activated 2024-12-17. AOIs: 01 Port Vila, 03 Rentapao, 05 Eton.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR782_AOI01_GRA_PRODUCT_v2.zip`, `EMSR782_AOI03_GRA_PRODUCT_v1.zip`, `EMSR782_AOI05_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 126; `areaOfInterestA` 3
- `product_type`: `GRA` 129
- `obj_type`: `Not Analysed` 115; `Image Footprint` 6; `Not Analysed - No data` 5; `<null>` 3
- `or_src_name`: `Not Applicable` 61; `Pleiades Neo` 61; `<null>` 3; `Pleiades-1A-1B` 2; `ESRI World Imagery` 2

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr782/emsr782-analysis-extent/emsr782-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR782](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../combined/areas-of-interest/README.md); `activation` = 'EMSR782' selects this activation's. Not in it: `imageFootprintA`.
