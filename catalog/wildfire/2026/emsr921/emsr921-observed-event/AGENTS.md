# emsr921-observed-event: agent guide

EMSR921, Wildfire in Aragon, Spain (Spain), activated 2026-08-15. AOIs: 01 Santa Cruz del la Seros.

Layers `observedEventA`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR921_AOI01_DEL_MONIT01_v1.zip`, `EMSR921_AOI01_DEL_PRODUCT_v1.zip`, `EMSR921_AOI01_FEP_PRODUCT_v1.zip`, `EMSR921_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 4,565; `observedEventL` 18
- `product_type`: `GRA` 2,293; `DEL` 2,071; `FEP` 219
- `event_type`: `8-Wildfire` 4,583
- `obj_desc`: `Forest Fire` 4,583
- `notation`: `Burnt area` 4,565; `Fire Fronts` 18
- `det_method`: `Semi-automatic extraction` 4,565; `Photo-interpretation` 18
- `dmg_src_name`: `SPOT-6-7` 3,564; `Sentinel-2` 1,019

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr921/emsr921-observed-event/emsr921-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR921](../README.md).
- AOI outlines: `aoi_number` joins [emsr921-analysis-extent](../emsr921-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR921' selects these rows.
