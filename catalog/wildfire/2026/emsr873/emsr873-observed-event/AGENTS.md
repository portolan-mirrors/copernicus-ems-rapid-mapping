# emsr873-observed-event: agent guide

EMSR873, Wildfire in Tuscany, Italy (Italy), activated 2026-05-01. AOIs: 01 Pisa.

Layers `observedEventA`, `observedEventP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR873_AOI01_DEL_PRODUCT_v1.zip`, `EMSR873_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 897; `observedEventP` 13
- `product_type`: `GRA` 575; `DEL` 335
- `event_type`: `8-Wildfire` 910
- `obj_desc`: `Forest Fire` 910
- `notation`: `Burnt area` 897; `Active Flames` 13
- `det_method`: `Semi-automatic extraction` 897; `Photo-interpretation` 13
- `dmg_src_name`: `SPOT-6-7` 575; `Legion` 335

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr873/emsr873-observed-event/emsr873-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR873](../README.md).
- AOI outlines: `aoi_number` joins [emsr873-analysis-extent](../emsr873-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR873' selects these rows.
