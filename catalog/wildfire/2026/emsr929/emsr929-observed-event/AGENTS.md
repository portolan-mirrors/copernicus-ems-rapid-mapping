# emsr929-observed-event: agent guide

EMSR929, Wildfire in Trapezitsa Mountain, Greece (Greece), activated 2026-09-06. AOIs: 01 Konitsa.

Layers `observedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR929_AOI01_DEL_MONIT01_v1.zip`, `EMSR929_AOI01_DEL_MONIT02_v1.zip`, `EMSR929_AOI01_DEL_MONIT03_v1.zip`, `EMSR929_AOI01_DEL_MONIT04_v1.zip`, `EMSR929_AOI01_DEL_MONIT05_v1.zip`, `EMSR929_AOI01_DEL_PRODUCT_v1.zip`, `EMSR929_AOI01_FEP_PRODUCT_v1.zip`, `EMSR929_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 901; `observedEventP` 50; `observedEventL` 1
- `product_type`: `DEL` 832; `GRA` 112; `FEP` 8
- `event_type`: `8-Wildfire` 952
- `obj_desc`: `Forest Fire` 952
- `notation`: `Burnt area` 901; `Active Flames` 50; `Fire Fronts` 1
- `det_method`: `Semi-automatic extraction` 785; `Photo-interpretation` 167
- `dmg_src_name`: `Sentinel-2` 543; `Legion` 409

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr929/emsr929-observed-event/emsr929-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR929](../README.md).
- AOI outlines: `aoi_number` joins [emsr929-analysis-extent](../emsr929-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR929' selects these rows.
