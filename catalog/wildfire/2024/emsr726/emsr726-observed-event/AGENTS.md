# emsr726-observed-event: agent guide

EMSR726, Forest Fires in Toledo District, Belize (Belize), activated 2024-05-23. AOIs: 01 Douglas da Silva, 02 San Pedro Columbia, 03 Monkey River Town, 04 Otoxha.

Layers `observedEventA`, `observedEventP`, `previousObservedEventA`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR726_AOI01_DEL_MONIT01_v1.zip`, `EMSR726_AOI01_DEL_MONIT02_v2.zip`, `EMSR726_AOI01_DEL_MONIT03_v1.zip`, `EMSR726_AOI01_DEL_PRODUCT_v2.zip`, `EMSR726_AOI02_DEL_MONIT01_v2.zip`, `EMSR726_AOI02_DEL_PRODUCT_v1.zip`, `EMSR726_AOI02_GRA_PRODUCT_v1.zip`, `EMSR726_AOI03_DEL_MONIT01_v2.zip`, `EMSR726_AOI03_DEL_PRODUCT_v1.zip`, `EMSR726_AOI04_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `observedEventA` 1,215; `observedEventP` 53; `previousObservedEventA` 28; `observedEventL` 9
- `product_type`: `GRA` 686; `DEL` 619
- `event_type`: `8-Wildfire` 1,305
- `obj_desc`: `Forest Fire` 1,305
- `notation`: `Burnt area` 1,215; `Active Flames` 53; `Previous burnt area` 28; `Fire Fronts` 9
- `det_method`: `Photo-interpretation` 1,074; `Semi-automatic extraction` 231
- `dmg_src_name`: `WorldView-3` 535; `SPOT-6-7` 488; `Sentinel-2` 170; `WorldView-2` 112

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr726/emsr726-observed-event/emsr726-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR726](../README.md).
- AOI outlines: `aoi_number` joins [emsr726-analysis-extent](../emsr726-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR726' selects these rows.
