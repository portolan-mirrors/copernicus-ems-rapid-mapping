# emsr680-analysis-extent: agent guide

EMSR680, Flood in Slovenia (Slovenia), activated 2023-08-04. AOIs: 01 Kranj, 03 Zalec, 04 Murska, 05 Solcava, 06 Luce, 07 Ljubno, 09 Gornji Grad, 10 Vucja, 11 Verzej, 12 Krapje, 13 Dolnja Bistrica, 14 Podvolovljek, 15 Prevalje.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR680_AOI01_DEL_PRODUCT_v2.zip`, `EMSR680_AOI03_DEL_PRODUCT_v1.zip`, `EMSR680_AOI03_FEP_PRODUCT_v1.zip`, `EMSR680_AOI04_DEL_PRODUCT_v1.zip`, `EMSR680_AOI05_GRA_PRODUCT_v1.zip`, `EMSR680_AOI06_GRA_PRODUCT_v1.zip`, `EMSR680_AOI07_GRA_PRODUCT_v1.zip`, `EMSR680_AOI09_GRA_PRODUCT_v2.zip`, `EMSR680_AOI10_GRA_PRODUCT_v1.zip`, `EMSR680_AOI11_GRA_PRODUCT_v1.zip`, `EMSR680_AOI12_GRA_PRODUCT_v1.zip`, `EMSR680_AOI13_GRA_PRODUCT_v1.zip`, `EMSR680_AOI14_GRA_PRODUCT_v2.zip`, `EMSR680_AOI15_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 56; `areaOfInterestA` 14
- `product_type`: `GRA` 54; `DEL` 13; `FEP` 3
- `obj_type`: `Image Footprint` 32; `Not Analysed` 18; `<null>` 14; `Not Analysed - No data` 6
- `or_src_name`: `Pleiades-1A-1B` 27; `<null>` 14; `GeoEye-1` 10; `Sentinel-1` 6; `SPOT-6-7` 4; `ESRI World Imagery` 4; `Aerial Imagery` 2; `Sentinel-2` 2; `WorldView-2` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr680/emsr680-analysis-extent/emsr680-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR680](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR680' selects this activation's. Not in it: `imageFootprintA`.
