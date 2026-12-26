# emsr851-observed-event: agent guide

EMSR851, Flood in  Sri Lanka (Sri Lanka), activated 2025-12-01. AOIs: 01 Colombo, 02 Kelani Ganga River, 03 Mahaveli Ganga River, 04 Hakgala, 05 Pulmoddai, 06 Angoda, 07 Malwana, 08 Pugoda, 09 Gampola, 10 Pottuvil, 11 Nainakadu, 13 Danowita, 15 Moragahakanda, 17 Saliyawewa, 18 Mannar, 19 Chemmalai, 20 Kaluwa Vaadi, 21 Mihintale.

Layers `floodDepthA`, `observedEventA`, `modelledEventA`, `maximumFloodExtentA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR851_AOI01_GRA_MONIT01_v1.zip`, `EMSR851_AOI01_GRA_PRODUCT_v1.zip`, `EMSR851_AOI02_DEL_MONIT01_v1.zip`, `EMSR851_AOI02_DEL_PRODUCT_v1.zip`, `EMSR851_AOI03_DEL_MONIT01_v1.zip`, `EMSR851_AOI04_GRA_PRODUCT_v1.zip`, `EMSR851_AOI05_DEL_PRODUCT_v1.zip`, `EMSR851_AOI05_GRA_MONIT01_v1.zip`, `EMSR851_AOI06_GRA_MONIT01_v1.zip`, `EMSR851_AOI06_GRA_MONIT02_v1.zip`, `EMSR851_AOI06_GRA_PRODUCT_v1.zip`, `EMSR851_AOI07_GRA_PRODUCT_v1.zip`, `EMSR851_AOI08_GRA_PRODUCT_v1.zip`, `EMSR851_AOI09_GRA_PRODUCT_v1.zip`, `EMSR851_AOI10_GRA_PRODUCT_v1.zip`, `EMSR851_AOI11_GRA_PRODUCT_v1.zip`, `EMSR851_AOI13_GRA_PRODUCT_v1.zip`, `EMSR851_AOI15_GRA_PRODUCT_v1.zip`, `EMSR851_AOI17_GRA_PRODUCT_v1.zip`, `EMSR851_AOI18_GRA_PRODUCT_v1.zip`, `EMSR851_AOI19_GRA_PRODUCT_v1.zip`, `EMSR851_AOI20_GRA_PRODUCT_v1.zip`, `EMSR851_AOI21_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 10,055; `observedEventA` 5,428; `modelledEventA` 2,196; `maximumFloodExtentA` 504
- `product_type`: `DEL` 14,535; `GRA` 3,648
- `event_type`: `<null>` 10,055; `5-Flood` 8,110; `6-Mass Movement` 18
- `obj_desc`: `Estimated Flood Depth` 10,055; `Riverine flood` 7,816; `Coastal flood` 204; `Flash flood` 90; `Landslide` 17; `Mudflow` 1
- `notation`: `<null>` 10,055; `Flooded area` 7,249; `Maximum flood extent` 504; `Flood trace` 357; `Not Applicable` 18
- `det_method`: `Modelling` 12,755; `Semi-automatic extraction` 5,008; `Photo-interpretation` 420
- `dmg_src_name`: `Not Applicable` 12,755; `Legion` 1,480; `GeoEye-1` 1,007; `PlanetScope` 878; `Pleiades Neo` 873; `Pleiades-1A-1B` 506; `WorldView-3` 504; `WorldView-2` 90; `Sentinel-2` 57; `GeoEye` 33
- `value`: `<null>` 8,128; `Below 0.50` 4,012; `0.50 to 1.00` 1,712; `1.00 to 2.00` 1,678; `2.00 to 4.00` 1,404; `Above 4.00` 1,249

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr851/emsr851-observed-event/emsr851-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR851](../README.md).
- AOI outlines: `aoi_number` joins [emsr851-analysis-extent](../emsr851-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR851' selects these rows.
