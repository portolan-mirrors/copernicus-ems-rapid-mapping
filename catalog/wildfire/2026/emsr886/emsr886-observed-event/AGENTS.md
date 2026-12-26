# emsr886-observed-event: agent guide

EMSR886, Wildfire in Rhineland-Palatinate, Germany (Germany), activated 2026-06-27. AOIs: 01 Bad Kreuznach.

Layers `observedEventA`, `observedEventP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR886_AOI01_DEL_MONIT01_v1.zip`, `EMSR886_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 335; `observedEventP` 1
- `product_type`: `DEL` 336
- `event_type`: `8-Wildfire` 336
- `obj_desc`: `Forest Fire` 336
- `notation`: `Burnt area` 335; `Active Flames` 1
- `det_method`: `Semi-automatic extraction` 335; `Photo-interpretation` 1
- `dmg_src_name`: `Legion` 336

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr886/emsr886-observed-event/emsr886-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR886](../README.md).
- AOI outlines: `aoi_number` joins [emsr886-analysis-extent](../emsr886-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR886' selects these rows.
