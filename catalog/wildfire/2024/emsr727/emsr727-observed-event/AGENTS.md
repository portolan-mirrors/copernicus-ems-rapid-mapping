# emsr727-observed-event: agent guide

EMSR727, Wildfires in Guatemala (Guatemala), activated 2024-05-24. AOIs: 01 Chahal, 02 La Quinta, 03 Paso Caballos, 04 El Peru, 05 Sierra del Lacandon, 06 La Union Barrios, 08 Jacaltenango.

Layers `observedEventA`, `observedEventP`, `previousObservedEventA`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR727_AOI01_DEL_MONIT01_v1.zip`, `EMSR727_AOI01_DEL_MONIT02_v1.zip`, `EMSR727_AOI01_DEL_MONIT03_v1.zip`, `EMSR727_AOI01_DEL_PRODUCT_v2.zip`, `EMSR727_AOI02_DEL_MONIT01_v1.zip`, `EMSR727_AOI02_DEL_PRODUCT_v1.zip`, `EMSR727_AOI03_DEL_MONIT01_v1.zip`, `EMSR727_AOI03_DEL_MONIT02_v1.zip`, `EMSR727_AOI03_DEL_MONIT03_v1.zip`, `EMSR727_AOI03_DEL_MONIT04_v1.zip`, `EMSR727_AOI03_DEL_MONIT05_v1.zip`, `EMSR727_AOI03_DEL_MONIT06_v1.zip`, `EMSR727_AOI03_DEL_MONIT07_v1.zip`, `EMSR727_AOI03_DEL_MONIT08_v1.zip`, `EMSR727_AOI03_DEL_PRODUCT_v1.zip`, `EMSR727_AOI04_DEL_MONIT01_v1.zip`, `EMSR727_AOI04_DEL_MONIT02_v1.zip`, `EMSR727_AOI04_DEL_MONIT03_v1.zip`, `EMSR727_AOI04_DEL_MONIT04_v1.zip`, `EMSR727_AOI04_DEL_MONIT05_v1.zip`, `EMSR727_AOI04_DEL_MONIT06_v1.zip`, `EMSR727_AOI04_DEL_PRODUCT_v1.zip`, `EMSR727_AOI04_GRA_PRODUCT_v1.zip`, `EMSR727_AOI05_DEL_MONIT01_v1.zip`, `EMSR727_AOI05_DEL_MONIT02_v1.zip`, `EMSR727_AOI05_DEL_MONIT03_v1.zip`, `EMSR727_AOI05_DEL_MONIT04_v1.zip`, `EMSR727_AOI05_DEL_PRODUCT_v1.zip`, `EMSR727_AOI06_DEL_MONIT01_v1.zip`, `EMSR727_AOI06_DEL_MONIT02_v1.zip`, `EMSR727_AOI06_DEL_PRODUCT_v1.zip`, `EMSR727_AOI08_DEL_PRODUCT_v1.zip`, `EMSR727_AOI08_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 14,048; `observedEventP` 456; `previousObservedEventA` 168; `observedEventL` 41
- `product_type`: `DEL` 13,026; `GRA` 1,687
- `event_type`: `8-Wildfire` 14,713
- `obj_desc`: `Forest Fire` 14,579; `Land fire: Brush, bush, Pasture` 134
- `notation`: `Burnt area` 14,048; `Active Flames` 456; `Previous burnt area` 168; `Fire Fronts` 41
- `det_method`: `Semi-automatic extraction` 11,506; `Photo-interpretation` 3,207
- `dmg_src_name`: `Sentinel-2` 5,758; `SPOT-6-7` 4,399; `WorldView-3` 2,060; `Pleiades-1A-1B` 1,756; `WorldView-2` 420; `GeoEye-1` 320

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr727/emsr727-observed-event/emsr727-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR727](../README.md).
- AOI outlines: `aoi_number` joins [emsr727-analysis-extent](../emsr727-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR727' selects these rows.
