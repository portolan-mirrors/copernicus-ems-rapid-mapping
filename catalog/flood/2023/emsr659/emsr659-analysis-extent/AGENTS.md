# emsr659-analysis-extent: agent guide

EMSR659, Flood in Emilia-Romagna, Italy (Italy), activated 2023-05-03. AOIs: 01 Spazzate-Sassatelli, 02 Lamone-Faenza, 03 Bagnacavallo, 04 Idice-Molinella, 05 Modigliana, 06 Fontanelice, 07 Pianoro.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR659_AOI01_DEL_PRODUCT_v2.zip`, `EMSR659_AOI01_GRA_PRODUCT_v2.zip`, `EMSR659_AOI02_DEL_PRODUCT_v2.zip`, `EMSR659_AOI02_GRA_PRODUCT_v2.zip`, `EMSR659_AOI03_DEL_PRODUCT_v1.zip`, `EMSR659_AOI03_GRA_PRODUCT_v1.zip`, `EMSR659_AOI04_DEL_PRODUCT_v1.zip`, `EMSR659_AOI04_FEP_PRODUCT_v1.zip`, `EMSR659_AOI04_GRA_PRODUCT_v1.zip`, `EMSR659_AOI05_GRA_PRODUCT_v2.zip`, `EMSR659_AOI06_GRA_PRODUCT_v1.zip`, `EMSR659_AOI07_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 46; `areaOfInterestA` 12
- `product_type`: `GRA` 39; `DEL` 17; `FEP` 2
- `obj_type`: `Image Footprint` 26; `Not Analysed` 20; `<null>` 12
- `or_src_name`: `Pleiades-1A-1B` 28; `<null>` 12; `ESRI World Imagery` 6; `Aerial Imagery` 4; `Sentinel-2` 3; `WorldView-2` 2; `Sentinel-1` 1; `PAZ-1` 1; `WorldView-3` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr659/emsr659-analysis-extent/emsr659-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR659](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR659' selects this activation's. Not in it: `imageFootprintA`.
