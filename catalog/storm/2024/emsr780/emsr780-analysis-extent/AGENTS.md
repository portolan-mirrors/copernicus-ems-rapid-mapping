# emsr780-analysis-extent: agent guide

EMSR780, Tropical Cyclone CHIDO in Mayotte, France (France), activated 2024-12-13. AOIs: 02 Koungou, 03 Kaweni, 04 Mamoudzou, 05 La Vigie, 06 Majicavo-Koropa, 07 Bandrele, 08 Dembeni.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR780_AOI02_GRA_PRODUCT_v1.zip`, `EMSR780_AOI03_GRA_PRODUCT_v1.zip`, `EMSR780_AOI04_GRA_PRODUCT_v1.zip`, `EMSR780_AOI05_GRA_PRODUCT_v1.zip`, `EMSR780_AOI06_GRA_PRODUCT_v1.zip`, `EMSR780_AOI07_GRA_PRODUCT_v1.zip`, `EMSR780_AOI08_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 43; `areaOfInterestA` 7
- `product_type`: `GRA` 50
- `obj_type`: `Not Analysed` 24; `Image Footprint` 19; `<null>` 7
- `or_src_name`: `Pleiades-1A-1B` 25; `Pleiades Neo` 10; `<null>` 7; `GeoEye-1` 4; `WorldView-3` 2; `WorldView-2` 1; `ESRI World Imagery` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr780/emsr780-analysis-extent/emsr780-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR780](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR780' selects this activation's. Not in it: `imageFootprintA`.
