# emsr909-observed-event: agent guide

EMSR909, Wildfires in Viotia, Greece (Greece), activated 2026-07-31. AOIs: 01 Vilia.

Layers `observedEventA`, `observedEventP`, `observedEventL`, `previousObservedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR909_AOI01_DEL_MONIT01_v1.zip`, `EMSR909_AOI01_DEL_MONIT02_v1.zip`, `EMSR909_AOI01_DEL_MONIT03_v1.zip`, `EMSR909_AOI01_DEL_MONIT04_v1.zip`, `EMSR909_AOI01_DEL_PRODUCT_v1.zip`, `EMSR909_AOI01_FEP_PRODUCT_v1.zip`, `EMSR909_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 2,912; `observedEventP` 80; `observedEventL` 28; `previousObservedEventA` 6
- `product_type`: `DEL` 2,423; `GRA` 583; `FEP` 20
- `event_type`: `8-Wildfire` 3,026
- `obj_desc`: `Land fire: Brush, bush, Pasture` 3,026
- `notation`: `Burnt area` 2,912; `Active Flames` 80; `Fire Fronts` 28; `Previous burnt area` 6
- `det_method`: `Semi-automatic extraction` 2,900; `Photo-interpretation` 126
- `dmg_src_name`: `Legion` 1,343; `Sentinel-2` 866; `SPOT-6-7` 817

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr909/emsr909-observed-event/emsr909-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR909](../README.md).
- AOI outlines: `aoi_number` joins [emsr909-analysis-extent](../emsr909-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR909' selects these rows.
