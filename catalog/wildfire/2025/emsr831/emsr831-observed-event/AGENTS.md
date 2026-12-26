# emsr831-observed-event: agent guide

EMSR831, Wildfire in Beiras e Serra da Estrela, Portugal (Portugal), activated 2025-08-11. AOIs: 01 Trancoso, 02 Barroca Grande.

Layers `observedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR831_AOI01_DEL_MONIT01_v1.zip`, `EMSR831_AOI01_DEL_MONIT02_v1.zip`, `EMSR831_AOI01_DEL_MONIT03_v1.zip`, `EMSR831_AOI01_DEL_MONIT04_v1.zip`, `EMSR831_AOI01_DEL_MONIT05_v1.zip`, `EMSR831_AOI01_DEL_MONIT06_v1.zip`, `EMSR831_AOI01_DEL_PRODUCT_v1.zip`, `EMSR831_AOI01_FEP_PRODUCT_v1.zip`, `EMSR831_AOI02_DEL_MONIT01_v1.zip`, `EMSR831_AOI02_DEL_MONIT02_v1.zip`, `EMSR831_AOI02_DEL_MONIT03_v1.zip`, `EMSR831_AOI02_DEL_MONIT04_v2.zip`, `EMSR831_AOI02_DEL_MONIT05_v1.zip`, `EMSR831_AOI02_DEL_MONIT06_v1.zip`, `EMSR831_AOI02_DEL_MONIT07_v1.zip`, `EMSR831_AOI02_DEL_MONIT08_v2.zip`, `EMSR831_AOI02_DEL_MONIT09_v1.zip`, `EMSR831_AOI02_DEL_MONIT10_v1.zip`, `EMSR831_AOI02_DEL_PRODUCT_v1.zip`, `EMSR831_AOI02_FEP_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 14,344; `observedEventP` 761; `observedEventL` 292
- `product_type`: `DEL` 15,273; `FEP` 124
- `event_type`: `8-Wildfire` 15,397
- `obj_desc`: `Forest Fire` 15,397
- `notation`: `Burnt area` 14,344; `Active Flames` 761; `Fire Fronts` 292
- `det_method`: `Semi-automatic extraction` 13,478; `Photo-interpretation` 1,919
- `dmg_src_name`: `SPOT-6-7` 8,851; `Sentinel-2` 3,295; `WorldView-2` 1,014; `Legion` 852; `Landsat-8` 726; `GeoEye-1` 575; `PlanetScope` 84

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr831/emsr831-observed-event/emsr831-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR831](../README.md).
- AOI outlines: `aoi_number` joins [emsr831-analysis-extent](../emsr831-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR831' selects these rows.
