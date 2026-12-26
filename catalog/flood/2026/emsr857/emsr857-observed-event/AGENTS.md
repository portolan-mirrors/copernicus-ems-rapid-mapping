# emsr857-observed-event: agent guide

EMSR857, Flood in  Mozambique and South Africa (Mozambique, South Africa), activated 2026-01-17. AOIs: 01 Chibabel, 02 Massiguita, 03 Boane, 04 Bela Vista, 05 Chinhangane, 06 Palmeira, 07 Massangena, 08 Nova Mambone, 09 Villa Arriage, 10 Beira, 11 Barragem de Macarretane, 12 Massingir Dam, 13 Pequenos Libombos Dam, 14 Corumana Dam, 17 Senteeko Dam.

Layers `floodDepthA`, `observedEventA`, `modelledEventA`, `maximumFloodExtentA`, `observedEventP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR857_AOI01_DEL_MONIT01_v1.zip`, `EMSR857_AOI01_DEL_MONIT02_v2.zip`, `EMSR857_AOI01_DEL_MONIT03_v1.zip`, `EMSR857_AOI01_DEL_MONIT04_v1.zip`, `EMSR857_AOI01_DEL_PRODUCT_v1.zip`, `EMSR857_AOI01_FEP_PRODUCT_v1.zip`, `EMSR857_AOI02_DEL_PRODUCT_v1.zip`, `EMSR857_AOI02_FEP_PRODUCT_v1.zip`, `EMSR857_AOI03_DEL_PRODUCT_v1.zip`, `EMSR857_AOI03_FEP_PRODUCT_v1.zip`, `EMSR857_AOI04_DEL_MONIT01_v1.zip`, `EMSR857_AOI04_DEL_MONIT02_v1.zip`, `EMSR857_AOI04_DEL_PRODUCT_v2.zip`, `EMSR857_AOI04_FEP_PRODUCT_v1.zip`, `EMSR857_AOI05_DEL_MONIT01_v1.zip`, `EMSR857_AOI05_DEL_PRODUCT_v1.zip`, `EMSR857_AOI05_FEP_PRODUCT_v2.zip`, `EMSR857_AOI06_DEL_MONIT01_v1.zip`, `EMSR857_AOI06_DEL_MONIT03_v2.zip`, `EMSR857_AOI06_DEL_MONIT04_v1.zip`, `EMSR857_AOI06_DEL_PRODUCT_v1.zip`, `EMSR857_AOI06_FEP_PRODUCT_v1.zip`, `EMSR857_AOI07_DEL_MONIT01_v2.zip`, `EMSR857_AOI07_DEL_PRODUCT_v2.zip`, `EMSR857_AOI07_FEP_PRODUCT_v1.zip`, `EMSR857_AOI08_DEL_PRODUCT_v2.zip`, `EMSR857_AOI08_FEP_PRODUCT_v1.zip`, `EMSR857_AOI09_DEL_MONIT01_v1.zip`, `EMSR857_AOI09_DEL_PRODUCT_v1.zip`, `EMSR857_AOI09_FEP_PRODUCT_v1.zip`, `EMSR857_AOI10_FEP_PRODUCT_v1.zip`, `EMSR857_AOI11_GRA_MONIT01_v1.zip`, `EMSR857_AOI11_GRA_PRODUCT_v1.zip`, `EMSR857_AOI12_GRA_PRODUCT_v1.zip`, `EMSR857_AOI13_GRA_MONIT01_v1.zip`, `EMSR857_AOI14_GRA_PRODUCT_v1.zip`, `EMSR857_AOI17_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 131,431; `observedEventA` 29,889; `modelledEventA` 22,924; `maximumFloodExtentA` 9,565; `observedEventP` 1
- `product_type`: `DEL` 184,646; `FEP` 8,161; `GRA` 1,003
- `event_type`: `<null>` 131,431; `5-Flood` 62,379
- `obj_desc`: `Estimated Flood Depth` 131,431; `Riverine flood` 57,773; `Flash flood` 4,606
- `notation`: `<null>` 131,431; `Flooded area` 52,547; `Maximum flood extent` 9,565; `Flood trace` 266; `Dike breach` 1
- `det_method`: `Modelling` 163,920; `Semi-automatic extraction` 29,841; `Photo-interpretation` 49
- `dmg_src_name`: `Not Applicable` 163,920; `Sentinel-1` 12,880; `COSMO-SkyMed Second Generation` 9,158; `ICEYE` 4,458; `TerraSAR-X` 1,398; `<null>` 609; `WorldView-3` 410; `PAZ-1` 384; `Legion` 324; `GeoEye-1` 206; `Pleiades Neo` 63
- `value`: `<null>` 62,379; `Below 0.50` 35,484; `2.00 to 4.00` 27,844; `0.50 to 1.00` 26,240; `1.00 to 2.00` 24,435; `Above 4.00` 17,428

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr857/emsr857-observed-event/emsr857-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR857](../README.md).
- AOI outlines: `aoi_number` joins [emsr857-analysis-extent](../emsr857-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR857' selects these rows.
