# emsr923-observed-event: agent guide

EMSR923, Wildfire In Skyros, Greece (Greece), activated 2026-08-15. AOIs: 01 Atsitsa.

Layers `observedEventA`, `observedEventP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR923_AOI01_DEL_MONIT01_v1.zip`, `EMSR923_AOI01_DEL_MONIT02_v1.zip`, `EMSR923_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 294; `observedEventP` 23
- `product_type`: `DEL` 317
- `event_type`: `8-Wildfire` 317
- `obj_desc`: `Forest Fire` 317
- `notation`: `Burnt area` 294; `Active Flames` 23
- `det_method`: `Semi-automatic extraction` 294; `Photo-interpretation` 23
- `dmg_src_name`: `Legion` 213; `SPOT-6-7` 104

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr923/emsr923-observed-event/emsr923-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR923](../README.md).
- AOI outlines: `aoi_number` joins [emsr923-analysis-extent](../emsr923-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR923' selects these rows.
