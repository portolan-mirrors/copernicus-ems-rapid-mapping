# emsr686-observed-event: agent guide

EMSR686, Wildfire in East Macedonia, Greece (Greece), activated 2023-08-20. AOIs: 01 Aristino.

Layers `observedEventP`, `observedEventA`, `observedEventL`, `previousObservedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR686_AOI01_DEL_MONIT01_v1.zip`, `EMSR686_AOI01_DEL_MONIT02_v3.zip`, `EMSR686_AOI01_DEL_MONIT03_v2.zip`, `EMSR686_AOI01_DEL_MONIT04_v1.zip`, `EMSR686_AOI01_DEL_MONIT05_v3.zip`, `EMSR686_AOI01_DEL_MONIT06_v1.zip`, `EMSR686_AOI01_DEL_MONIT07_v1.zip`, `EMSR686_AOI01_DEL_MONIT08_v1.zip`, `EMSR686_AOI01_DEL_MONIT09_v1.zip`, `EMSR686_AOI01_DEL_PRODUCT_v2.zip`, `EMSR686_AOI01_FEP_PRODUCT_v3.zip`.

Rows by value:

- `source_layer`: `observedEventP` 519; `observedEventA` 509; `observedEventL` 88; `previousObservedEventA` 15
- `product_type`: `DEL` 1,127; `FEP` 4
- `event_type`: `8-Wildfire` 1,131
- `obj_desc`: `Forest Fire` 1,131
- `notation`: `Active Flames` 519; `Burnt area` 509; `Fire Fronts` 88; `Previous burnt area` 15
- `det_method`: `Photo-interpretation` 1,130; `Semi-automatic extraction` 1
- `dmg_src_name`: `WorldView-2` 386; `GeoEye-1` 296; `WorldView-3` 276; `SPOT-6-7` 131; `Sentinel-2` 38; `Sentinel-3` 4

`notation` = `Active Flames` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr686/emsr686-observed-event/emsr686-observed-event.parquet')
WHERE "notation" = 'Active Flames'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR686](../README.md).
- AOI outlines: `aoi_number` joins [emsr686-analysis-extent](../emsr686-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR686' selects these rows.
