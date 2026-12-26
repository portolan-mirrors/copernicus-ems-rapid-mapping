# emsr767-observed-event: agent guide

EMSR767, Wildfire in Corinthia, Greece (Greece), activated 2024-09-29. AOIs: 01 Rozena.

Layers `observedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR767_AOI01_DEL_MONIT01_v1.zip`, `EMSR767_AOI01_DEL_MONIT02_v1.zip`, `EMSR767_AOI01_DEL_MONIT03_v1.zip`, `EMSR767_AOI01_DEL_PRODUCT_v1.zip`, `EMSR767_AOI01_FEP_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 687; `observedEventP` 129; `observedEventL` 36
- `product_type`: `DEL` 849; `FEP` 3
- `event_type`: `8-Wildfire` 852
- `obj_desc`: `Forest Fire` 849; `Land fire: Brush, bush, Pasture` 3
- `notation`: `Burnt area` 687; `Active Flames` 129; `Fire Fronts` 36
- `det_method`: `Semi-automatic extraction` 619; `Photo-interpretation` 233
- `dmg_src_name`: `SPOT-6-7` 676; `Pleiades-1A-1B` 139; `GeoEye-1` 34; `Sentinel-2` 3

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr767/emsr767-observed-event/emsr767-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR767](../README.md).
- AOI outlines: `aoi_number` joins [emsr767-analysis-extent](../emsr767-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR767' selects these rows.
