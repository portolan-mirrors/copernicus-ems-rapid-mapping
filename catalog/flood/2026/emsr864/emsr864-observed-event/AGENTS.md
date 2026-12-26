# emsr864-observed-event: agent guide

EMSR864, Flood in Portugal and Spain (Portugal), activated 2026-02-03. AOIs: 01 Ermidas Sado, 02 Rio de Moinhos, 03 Salvaterra de Magos, 04 Leiria, 05 Coimbra, 06 Aveiro, 11 Barcelos, 12 Ponte de Lima, 13 Chaves, 14 Tomar, 15 Mertola, 17 Mira River, 18 Minho river, 19 Marinha Grande North, 20 Marinha Grande South, 21 Leiria West, 22 Leiria East, 23 Cavalinhos, 24 Porto Do Carro, 25 Barreira.

Layers `floodDepthA`, `modelledEventA`, `maximumFloodExtentA`, `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR864_AOI01_DEL_MONIT01_v2.zip`, `EMSR864_AOI01_DEL_MONIT02_v1.zip`, `EMSR864_AOI01_DEL_PRODUCT_v1.zip`, `EMSR864_AOI02_DEL_MONIT01_v1.zip`, `EMSR864_AOI02_DEL_MONIT02_v1.zip`, `EMSR864_AOI02_DEL_MONIT03_v1.zip`, `EMSR864_AOI02_DEL_PRODUCT_v1.zip`, `EMSR864_AOI03_DEL_MONIT01_v2.zip`, `EMSR864_AOI03_DEL_MONIT02_v1.zip`, `EMSR864_AOI03_DEL_PRODUCT_v1.zip`, `EMSR864_AOI04_DEL_MONIT01_v1.zip`, `EMSR864_AOI04_DEL_MONIT02_v1.zip`, `EMSR864_AOI04_DEL_PRODUCT_v1.zip`, `EMSR864_AOI05_DEL_MONIT01_v1.zip`, `EMSR864_AOI05_DEL_MONIT02_v1.zip`, `EMSR864_AOI05_DEL_MONIT03_v1.zip`, `EMSR864_AOI05_DEL_MONIT04_v1.zip`, `EMSR864_AOI05_DEL_PRODUCT_v2.zip`, `EMSR864_AOI06_DEL_MONIT01_v1.zip`, `EMSR864_AOI06_DEL_MONIT02_v1.zip`, `EMSR864_AOI06_DEL_PRODUCT_v2.zip`, `EMSR864_AOI11_DEL_MONIT01_v1.zip`, `EMSR864_AOI11_DEL_PRODUCT_v1.zip`, `EMSR864_AOI12_DEL_MONIT01_v1.zip`, `EMSR864_AOI12_DEL_MONIT02_v1.zip`, `EMSR864_AOI12_DEL_PRODUCT_v1.zip`, `EMSR864_AOI13_DEL_MONIT01_v1.zip`, `EMSR864_AOI13_DEL_MONIT02_v1.zip`, `EMSR864_AOI13_DEL_PRODUCT_v1.zip`, `EMSR864_AOI14_DEL_MONIT01_v1.zip`, `EMSR864_AOI15_DEL_MONIT01_v1.zip`, `EMSR864_AOI15_DEL_PRODUCT_v1.zip`, `EMSR864_AOI17_DEL_MONIT01_v2.zip`, `EMSR864_AOI17_DEL_MONIT02_v1.zip`, `EMSR864_AOI17_DEL_PRODUCT_v2.zip`, `EMSR864_AOI18_DEL_PRODUCT_v1.zip`, `EMSR864_AOI19_GRA_PRODUCT_v1.zip`, `EMSR864_AOI20_GRA_PRODUCT_v1.zip`, `EMSR864_AOI21_GRA_PRODUCT_v1.zip`, `EMSR864_AOI22_GRA_PRODUCT_v1.zip`, `EMSR864_AOI23_GRA_PRODUCT_v1.zip`, `EMSR864_AOI24_GRA_PRODUCT_v1.zip`, `EMSR864_AOI25_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 84,950; `modelledEventA` 31,013; `maximumFloodExtentA` 18,426; `observedEventA` 16,366
- `product_type`: `DEL` 149,136; `GRA` 1,619
- `event_type`: `<null>` 84,950; `5-Flood` 63,302; `998-Other` 1,610; `5` 889; `6-Mass Movement` 4
- `obj_desc`: `Estimated Flood Depth` 84,950; `Riverine flood` 60,637; `Coastal flood` 2,662; `Other` 1,610; `51` 889; `Flash flood` 3; `Mudflow` 2; `Landslide` 2
- `notation`: `<null>` 84,950; `Flooded area` 45,764; `Maximum flood extent` 18,100; `Loss of tree cover` 1,610; `507` 326; `Not Applicable` 4; `Flood trace` 1
- `det_method`: `Modelling` 133,500; `Semi-automatic extraction` 14,873; `Photo-interpretation` 1,493; `4` 889
- `dmg_src_name`: `Not Applicable` 131,468; `Sentinel-1` 4,185; `RADARSAT-2` 3,941; `ICEYE` 3,850; `PAZ-1` 2,838; `COSMO-SkyMed Second Generation` 1,753; `Legion` 1,619; `COSMO-SkyMed` 1,101
- `value`: `<null>` 65,805; `Below 0.50` 40,487; `0.50 to 1.00` 18,267; `1.00 to 2.00` 12,064; `2.00 to 4.00` 9,063; `Above 4.00` 5,069

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr864/emsr864-observed-event/emsr864-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR864](../README.md).
- AOI outlines: `aoi_number` joins [emsr864-analysis-extent](../emsr864-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR864' selects these rows.
