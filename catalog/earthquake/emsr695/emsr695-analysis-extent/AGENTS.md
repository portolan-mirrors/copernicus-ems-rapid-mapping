# emsr695-analysis-extent: agent guide

EMSR695, Earthquake in Marrakesh-Safi Region, Morocco (Morocco), activated 2023-09-09. AOIs: 01 Tamarirt, 02 Amizmiz, 03 Asni, 04 Assakoui-Ighil, 05 Aourir, 06 Imzilene, 07 Talat-NYaaqoub, 08 Tahnaout.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR695_AOI01_GRA_PRODUCT_v1.zip`, `EMSR695_AOI02_GRA_PRODUCT_v1.zip`, `EMSR695_AOI03_GRA_PRODUCT_v4.zip`, `EMSR695_AOI04_GRA_PRODUCT_v3.zip`, `EMSR695_AOI05_GRA_PRODUCT_v2.zip`, `EMSR695_AOI06_GRA_PRODUCT_v2.zip`, `EMSR695_AOI07_GRA_PRODUCT_v2.zip`, `EMSR695_AOI08_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 19; `areaOfInterestA` 8
- `product_type`: `GRA` 27
- `obj_type`: `Image Footprint` 16; `<null>` 8; `Not Analysed - No data` 3
- `or_src_name`: `<null>` 8; `Pleiades-1A-1B` 6; `ESRI World Imagery` 6; `Other` 4; `WorldView-3` 3

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr695/emsr695-analysis-extent/emsr695-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR695](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../combined/areas-of-interest/README.md); `activation` = 'EMSR695' selects this activation's. Not in it: `imageFootprintA`.
