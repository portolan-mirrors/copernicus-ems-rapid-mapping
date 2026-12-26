# emsr692-observed-event: agent guide

EMSR692, Flood in Greece (Greece), activated 2023-09-05. AOIs: 01 Magnesia, 02 Palamas, 03 Larissa, 04 Stefanovikio, 05 Karditsa, 06 Keramidi, 07 Kalamaki.

Layers `waterDepthA`, `observedEventA`, `maximumWaterExtentA`, `waterExtentA`, `observedEventP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR692_AOI01_DEL_MONIT01_v3.zip`, `EMSR692_AOI01_DEL_MONIT02_v4.zip`, `EMSR692_AOI01_DEL_MONIT03_v3.zip`, `EMSR692_AOI02_DEL_MONIT01_v3.zip`, `EMSR692_AOI02_DEL_MONIT02_v2.zip`, `EMSR692_AOI02_DEL_MONIT03_v3.zip`, `EMSR692_AOI02_DEL_MONIT04_v2.zip`, `EMSR692_AOI02_DEL_MONIT05_v2.zip`, `EMSR692_AOI02_DEL_PRODUCT_v2.zip`, `EMSR692_AOI03_DEL_MONIT01_v3.zip`, `EMSR692_AOI03_DEL_MONIT02_v2.zip`, `EMSR692_AOI03_DEL_MONIT03_v2.zip`, `EMSR692_AOI03_DEL_MONIT04_v2.zip`, `EMSR692_AOI03_DEL_MONIT05_v2.zip`, `EMSR692_AOI03_DEL_PRODUCT_v3.zip`, `EMSR692_AOI04_DEL_MONIT01_v3.zip`, `EMSR692_AOI04_DEL_MONIT02_v2.zip`, `EMSR692_AOI04_DEL_MONIT03_v3.zip`, `EMSR692_AOI04_DEL_MONIT04_v2.zip`, `EMSR692_AOI04_DEL_PRODUCT_v2.zip`, `EMSR692_AOI05_DEL_MONIT01_v2.zip`, `EMSR692_AOI05_DEL_MONIT02_v3.zip`, `EMSR692_AOI05_DEL_MONIT03_v3.zip`, `EMSR692_AOI05_DEL_MONIT04_v2.zip`, `EMSR692_AOI05_DEL_MONIT05_v2.zip`, `EMSR692_AOI05_DEL_PRODUCT_v2.zip`, `EMSR692_AOI06_DEL_MONIT01_v3.zip`, `EMSR692_AOI07_DEL_MONIT01_v2.zip`.

Rows by value:

- `source_layer`: `waterDepthA` 90,599; `observedEventA` 32,030; `maximumWaterExtentA` 20,537; `waterExtentA` 15,263; `observedEventP` 20
- `product_type`: `DEL` 158,449
- `event_type`: `<null>` 126,399; `5-Flood` 32,050
- `obj_desc`: `Water Depth` 90,599; `Riverine flood` 32,050; `Maximum Water Extent` 20,537; `Water Extent` 15,263
- `notation`: `<null>` 90,599; `Not Applicable` 35,737; `Flood trace` 16,758; `Flooded area` 15,272; `997` 63; `Dike breach` 20
- `det_method`: `Semi-automatic extraction` 153,661; `Photo-interpretation` 2,502; `Automatic extraction` 2,286
- `dmg_src_name`: `Not Applicable` 126,399; `GeoEye-1` 12,656; `SPOT-6-7` 6,336; `Sentinel-1` 6,276; `WorldView-3` 3,352; `Sentinel-2` 2,038; `WorldView-2` 1,392
- `value`: `<null>` 67,850; `0.15 - 0.50` 35,566; `0.50 - 1.00` 29,884; `1.00 - 2.00` 17,067; `2.00 - 4.00` 6,577; `4.00 - 6.00` 1,505

`notation` = `Not Applicable` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr692/emsr692-observed-event/emsr692-observed-event.parquet')
WHERE "notation" = 'Not Applicable'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR692](../README.md).
- AOI outlines: `aoi_number` joins [emsr692-analysis-extent](../emsr692-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR692' selects these rows.
