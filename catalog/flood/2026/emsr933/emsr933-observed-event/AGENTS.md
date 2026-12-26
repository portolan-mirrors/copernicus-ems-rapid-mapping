# emsr933-observed-event: agent guide

EMSR933, Flood in Crete, Greece (Greece), activated 2026-10-04. AOIs: 01 Kastelli, 03 Tzermiado, 04 Agios Ioannis, 06 Agios Nikolaos, 07 Omalos.

Layers `observedEventA`, `floodDepthA`, `modelledEventA`, `maximumFloodExtentA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR933_AOI01_DEL_MONIT01_v1.zip`, `EMSR933_AOI03_DEL_MONIT02_v1.zip`, `EMSR933_AOI03_DEL_PRODUCT_v1.zip`, `EMSR933_AOI03_GRA_PRODUCT_v1.zip`, `EMSR933_AOI04_DEL_MONIT01_v1.zip`, `EMSR933_AOI06_DEL_MONIT01_v1.zip`, `EMSR933_AOI07_DEL_MONIT01_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 6,983; `floodDepthA` 281; `modelledEventA` 117; `maximumFloodExtentA` 12
- `product_type`: `GRA` 6,160; `DEL` 1,233
- `event_type`: `5-Flood` 7,111; `<null>` 281; `6-Mass Movement` 1
- `obj_desc`: `Flash flood` 7,026; `Estimated Flood Depth` 281; `Riverine flood` 85; `Mudflow` 1
- `notation`: `Flood trace` 6,211; `Flooded area` 888; `<null>` 281; `Maximum flood extent` 12; `Not Applicable` 1
- `det_method`: `Semi-automatic extraction` 6,934; `Modelling` 410; `Photo-interpretation` 49
- `dmg_src_name`: `Legion` 6,322; `GeoEye-1` 618; `Not Applicable` 410; `WorldView-3` 30; `Sentinel-1` 13
- `value`: `<null>` 7,112; `Below 0.50` 215; `0.50 to 1.00` 25; `1.00 to 2.00` 23; `2.00 to 4.00` 14; `Above 4.00` 4

`notation` = `Flood trace` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr933/emsr933-observed-event/emsr933-observed-event.parquet')
WHERE "notation" = 'Flood trace'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR933](../README.md).
- AOI outlines: `aoi_number` joins [emsr933-analysis-extent](../emsr933-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR933' selects these rows.
