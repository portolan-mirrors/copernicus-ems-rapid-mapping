# emsr857-analysis-extent: agent guide

EMSR857, Flood in  Mozambique and South Africa (Mozambique, South Africa), activated 2026-01-17. AOIs: 01 Chibabel, 02 Massiguita, 03 Boane, 04 Bela Vista, 05 Chinhangane, 06 Palmeira, 07 Massangena, 08 Nova Mambone, 09 Villa Arriage, 10 Beira, 11 Barragem de Macarretane, 12 Massingir Dam, 13 Pequenos Libombos Dam, 14 Corumana Dam, 17 Senteeko Dam.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR857_AOI01_DEL_MONIT01_v1.zip`, `EMSR857_AOI01_DEL_MONIT02_v2.zip`, `EMSR857_AOI01_DEL_MONIT03_v1.zip`, `EMSR857_AOI01_DEL_MONIT04_v1.zip`, `EMSR857_AOI01_DEL_PRODUCT_v1.zip`, `EMSR857_AOI01_FEP_PRODUCT_v1.zip`, `EMSR857_AOI02_DEL_PRODUCT_v1.zip`, `EMSR857_AOI02_FEP_PRODUCT_v1.zip`, `EMSR857_AOI03_DEL_PRODUCT_v1.zip`, `EMSR857_AOI03_FEP_PRODUCT_v1.zip`, `EMSR857_AOI04_DEL_MONIT01_v1.zip`, `EMSR857_AOI04_DEL_MONIT02_v1.zip`, `EMSR857_AOI04_DEL_PRODUCT_v2.zip`, `EMSR857_AOI04_FEP_PRODUCT_v1.zip`, `EMSR857_AOI05_DEL_MONIT01_v1.zip`, `EMSR857_AOI05_DEL_PRODUCT_v1.zip`, `EMSR857_AOI05_FEP_PRODUCT_v2.zip`, `EMSR857_AOI06_DEL_MONIT01_v1.zip`, `EMSR857_AOI06_DEL_MONIT03_v2.zip`, `EMSR857_AOI06_DEL_MONIT04_v1.zip`, `EMSR857_AOI06_DEL_PRODUCT_v1.zip`, `EMSR857_AOI06_FEP_PRODUCT_v1.zip`, `EMSR857_AOI07_DEL_MONIT01_v2.zip`, `EMSR857_AOI07_DEL_PRODUCT_v2.zip`, `EMSR857_AOI07_FEP_PRODUCT_v1.zip`, `EMSR857_AOI08_DEL_PRODUCT_v2.zip`, `EMSR857_AOI08_FEP_PRODUCT_v1.zip`, `EMSR857_AOI09_DEL_MONIT01_v1.zip`, `EMSR857_AOI09_DEL_PRODUCT_v1.zip`, `EMSR857_AOI09_FEP_PRODUCT_v1.zip`, `EMSR857_AOI10_FEP_PRODUCT_v1.zip`, `EMSR857_AOI11_GRA_MONIT01_v1.zip`, `EMSR857_AOI11_GRA_PRODUCT_v1.zip`, `EMSR857_AOI12_GRA_PRODUCT_v1.zip`, `EMSR857_AOI13_GRA_MONIT01_v1.zip`, `EMSR857_AOI14_GRA_PRODUCT_v1.zip`, `EMSR857_AOI17_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 78; `imageFootprintA` 69; `areaOfInterestA` 37
- `product_type`: `GRA` 96; `DEL` 67; `FEP` 21
- `obj_type`: `Not Analysed` 78; `Image Footprint` 65; `<null>` 37; `Not Analysed - No data` 4
- `or_src_name`: `Pleiades Neo` 46; `<null>` 37; `WorldView-3` 30; `Sentinel-1` 17; `ESRI World Imagery` 14; `Sentinel-2` 12; `COSMO-SkyMed Second Generation` 8; `ICEYE` 7; `GeoEye-1` 5; `Legion` 4; `TerraSAR-X` 2; `Not Applicable` 1; `PAZ-1` 1

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr857/emsr857-analysis-extent/emsr857-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR857](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR857' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
