# emsr917-observed-event: agent guide

EMSR917, Wildfire in Lura National Park, Albania (Albania), activated 2026-08-12. AOIs: 01 Lura National Park, 02 Kruje.

Layers `observedEventA`, `previousObservedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR917_AOI01_DEL_MONIT01_v1.zip`, `EMSR917_AOI01_DEL_MONIT02_v1.zip`, `EMSR917_AOI01_DEL_MONIT03_v1.zip`, `EMSR917_AOI01_DEL_MONIT04_v1.zip`, `EMSR917_AOI01_DEL_MONIT05_v1.zip`, `EMSR917_AOI01_DEL_MONIT06_v1.zip`, `EMSR917_AOI01_DEL_MONIT07_v1.zip`, `EMSR917_AOI01_DEL_PRODUCT_v1.zip`, `EMSR917_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 841; `previousObservedEventA` 90; `observedEventP` 56; `observedEventL` 2
- `product_type`: `DEL` 740; `GRA` 249
- `event_type`: `8-Wildfire` 989
- `obj_desc`: `Forest Fire` 740; `Land fire: Brush, bush, Pasture` 249
- `notation`: `Burnt area` 841; `Previous burnt area` 90; `Active Flames` 56; `Fire Fronts` 2
- `det_method`: `Semi-automatic extraction` 945; `Photo-interpretation` 44
- `dmg_src_name`: `Legion` 696; `SPOT-6-7` 177; `Pleiades-1A-1B` 90; `Sentinel-2` 26

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr917/emsr917-observed-event/emsr917-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR917](../README.md).
- AOI outlines: `aoi_number` joins [emsr917-analysis-extent](../emsr917-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR917' selects these rows.
