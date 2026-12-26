# emsr904-observed-event: agent guide

EMSR904, Wildfire in Aviemore, United Kingdom (United Kingdom), activated 2026-07-24. AOIs: 01 Aviemore.

Layers `observedEventA`, `observedEventP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR904_AOI01_DEL_MONIT01_v1.zip`, `EMSR904_AOI01_DEL_PRODUCT_v1.zip`, `EMSR904_AOI01_FEP_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 218; `observedEventP` 2
- `product_type`: `DEL` 200; `FEP` 20
- `event_type`: `8-Wildfire` 220
- `obj_desc`: `Forest Fire` 220
- `notation`: `Burnt area` 218; `Active Flames` 2
- `det_method`: `Semi-automatic extraction` 218; `Photo-interpretation` 2
- `dmg_src_name`: `Sentinel-2` 220

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr904/emsr904-observed-event/emsr904-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR904](../README.md).
- AOI outlines: `aoi_number` joins [emsr904-analysis-extent](../emsr904-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR904' selects these rows.
