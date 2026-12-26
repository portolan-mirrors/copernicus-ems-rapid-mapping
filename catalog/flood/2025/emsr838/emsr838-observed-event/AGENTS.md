# emsr838-observed-event: agent guide

EMSR838, Flood in Pakistan (Pakistan), activated 2025-08-29. AOIs: 01 Rasoo Nagar, 02 Sharaqpur, 03 Pir Khalis, 04 Najabat, 05 Trimmu, 07 Sahuka, 08 Vanike, 10 Daggar, 11 Wakeel Abad.

Layers `floodDepthA`, `observedEventA`, `maximumFloodExtentA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR838_AOI01_DEL_MONIT01_v1.zip`, `EMSR838_AOI01_DEL_PRODUCT_v1.zip`, `EMSR838_AOI02_DEL_MONIT01_v1.zip`, `EMSR838_AOI02_DEL_MONIT02_v1.zip`, `EMSR838_AOI02_DEL_PRODUCT_v1.zip`, `EMSR838_AOI03_DEL_MONIT01_v1.zip`, `EMSR838_AOI03_DEL_MONIT02_v1.zip`, `EMSR838_AOI03_DEL_PRODUCT_v2.zip`, `EMSR838_AOI04_DEL_MONIT01_v1.zip`, `EMSR838_AOI04_DEL_PRODUCT_v1.zip`, `EMSR838_AOI05_DEL_MONIT01_v1.zip`, `EMSR838_AOI05_DEL_MONIT02_v1.zip`, `EMSR838_AOI05_DEL_MONIT03_v1.zip`, `EMSR838_AOI05_DEL_MONIT04_v1.zip`, `EMSR838_AOI05_DEL_PRODUCT_v1.zip`, `EMSR838_AOI07_DEL_MONIT01_v1.zip`, `EMSR838_AOI07_DEL_PRODUCT_v2.zip`, `EMSR838_AOI08_DEL_MONIT01_v1.zip`, `EMSR838_AOI08_DEL_PRODUCT_v1.zip`, `EMSR838_AOI10_GRA_PRODUCT_v1.zip`, `EMSR838_AOI11_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 88,158; `observedEventA` 31,545; `maximumFloodExtentA` 20,482
- `product_type`: `DEL` 133,338; `GRA` 6,847
- `event_type`: `<null>` 88,158; `5-Flood` 52,020; `6-Mass Movement` 7
- `obj_desc`: `Estimated Flood Depth` 88,158; `Riverine flood` 50,100; `Flash flood` 1,920; `Landslide` 7
- `notation`: `<null>` 88,158; `Flooded area` 27,156; `Maximum flood extent` 20,482; `Flood trace` 4,382; `Not Applicable` 7
- `det_method`: `Semi-automatic extraction` 131,750; `2` 8,428; `Photo-interpretation` 7
- `dmg_src_name`: `Not Applicable` 104,752; `ICEYE` 15,721; `Sentinel-1` 8,277; `Pleiades Neo` 6,847; `COSMO-SkyMed Second Generation` 3,978; `COSMO-SkyMed` 610
- `value`: `<null>` 52,027; `Below 0.50` 42,615; `0.50 - 1.00` 22,299; `1.00 - 2.00` 14,409; `2.00 - 4.00` 7,931; `4.00 - 6.00` 904

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr838/emsr838-observed-event/emsr838-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR838](../README.md).
- AOI outlines: `aoi_number` joins [emsr838-analysis-extent](../emsr838-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR838' selects these rows.
