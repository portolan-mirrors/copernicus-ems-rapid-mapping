# emsr864-analysis-extent: agent guide

EMSR864, Flood in Portugal and Spain (Portugal), activated 2026-02-03. AOIs: 01 Ermidas Sado, 02 Rio de Moinhos, 03 Salvaterra de Magos, 04 Leiria, 05 Coimbra, 06 Aveiro, 11 Barcelos, 12 Ponte de Lima, 13 Chaves, 14 Tomar, 15 Mertola, 17 Mira River, 18 Minho river, 19 Marinha Grande North, 20 Marinha Grande South, 21 Leiria West, 22 Leiria East, 23 Cavalinhos, 24 Porto Do Carro, 25 Barreira.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR864_AOI01_DEL_MONIT01_v2.zip`, `EMSR864_AOI01_DEL_MONIT02_v1.zip`, `EMSR864_AOI01_DEL_PRODUCT_v1.zip`, `EMSR864_AOI02_DEL_MONIT01_v1.zip`, `EMSR864_AOI02_DEL_MONIT02_v1.zip`, `EMSR864_AOI02_DEL_MONIT03_v1.zip`, `EMSR864_AOI02_DEL_PRODUCT_v1.zip`, `EMSR864_AOI03_DEL_MONIT01_v2.zip`, `EMSR864_AOI03_DEL_MONIT02_v1.zip`, `EMSR864_AOI03_DEL_PRODUCT_v1.zip`, `EMSR864_AOI04_DEL_MONIT01_v1.zip`, `EMSR864_AOI04_DEL_MONIT02_v1.zip`, `EMSR864_AOI04_DEL_PRODUCT_v1.zip`, `EMSR864_AOI05_DEL_MONIT01_v1.zip`, `EMSR864_AOI05_DEL_MONIT02_v1.zip`, `EMSR864_AOI05_DEL_MONIT03_v1.zip`, `EMSR864_AOI05_DEL_MONIT04_v1.zip`, `EMSR864_AOI05_DEL_PRODUCT_v2.zip`, `EMSR864_AOI06_DEL_MONIT01_v1.zip`, `EMSR864_AOI06_DEL_MONIT02_v1.zip`, `EMSR864_AOI06_DEL_PRODUCT_v2.zip`, `EMSR864_AOI11_DEL_MONIT01_v1.zip`, `EMSR864_AOI11_DEL_PRODUCT_v1.zip`, `EMSR864_AOI12_DEL_MONIT01_v1.zip`, `EMSR864_AOI12_DEL_MONIT02_v1.zip`, `EMSR864_AOI12_DEL_PRODUCT_v1.zip`, `EMSR864_AOI13_DEL_MONIT01_v1.zip`, `EMSR864_AOI13_DEL_MONIT02_v1.zip`, `EMSR864_AOI13_DEL_PRODUCT_v1.zip`, `EMSR864_AOI14_DEL_MONIT01_v1.zip`, `EMSR864_AOI15_DEL_MONIT01_v1.zip`, `EMSR864_AOI15_DEL_PRODUCT_v1.zip`, `EMSR864_AOI17_DEL_MONIT01_v2.zip`, `EMSR864_AOI17_DEL_MONIT02_v1.zip`, `EMSR864_AOI17_DEL_PRODUCT_v2.zip`, `EMSR864_AOI18_DEL_PRODUCT_v1.zip`, `EMSR864_AOI19_GRA_PRODUCT_v1.zip`, `EMSR864_AOI20_GRA_PRODUCT_v1.zip`, `EMSR864_AOI21_GRA_PRODUCT_v1.zip`, `EMSR864_AOI22_GRA_PRODUCT_v1.zip`, `EMSR864_AOI23_GRA_PRODUCT_v1.zip`, `EMSR864_AOI24_GRA_PRODUCT_v1.zip`, `EMSR864_AOI25_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 111; `areaOfInterestA` 43
- `product_type`: `DEL` 133; `GRA` 21
- `obj_type`: `Image Footprint` 84; `<null>` 43; `Not Analysed - No data` 27
- `or_src_name`: `<null>` 43; `Sentinel-2` 25; `Sentinel-1` 22; `ESRI World Imagery` 14; `COSMO-SkyMed Second Generation` 12; `ICEYE` 11; `PAZ-1` 8; `Legion` 7; `COSMO-SkyMed` 5; `RADARSAT-2` 4; `WorldView-2` 3

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr864/emsr864-analysis-extent/emsr864-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR864](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR864' selects this activation's. Not in it: `imageFootprintA`.
