# emsr896-observed-event: agent guide

EMSR896, Wildfire in Aragon, Spain (Spain), activated 2026-07-16. AOIs: 01 Asin.

Layers `observedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR896_AOI01_DEL_MONIT01_v1.zip`, `EMSR896_AOI01_DEL_MONIT02_v1.zip`, `EMSR896_AOI01_DEL_PRODUCT_v1.zip`, `EMSR896_AOI01_FEP_PRODUCT_v2.zip`, `EMSR896_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 2,964; `observedEventP` 83; `observedEventL` 18
- `product_type`: `DEL` 2,451; `GRA` 473; `FEP` 141
- `event_type`: `8-Wildfire` 3,065
- `obj_desc`: `Forest Fire` 3,065
- `notation`: `Burnt area` 2,964; `Active Flames` 83; `Fire Fronts` 18
- `det_method`: `Photo-interpretation` 2,478; `Semi-automatic extraction` 587
- `dmg_src_name`: `Legion` 1,382; `Sentinel-2` 1,210; `SPOT-6-7` 473

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr896/emsr896-observed-event/emsr896-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR896](../README.md).
- AOI outlines: `aoi_number` joins [emsr896-analysis-extent](../emsr896-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR896' selects these rows.
