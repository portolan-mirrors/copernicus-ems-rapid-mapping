# emsr930-observed-event: agent guide

EMSR930, Storm in Basilicata, Italy. (Italy), activated 2026-09-07. AOIs: 01 Policoro.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR930_AOI01_GRA_MONIT01_v1.zip`, `EMSR930_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 5
- `product_type`: `GRA` 5
- `event_type`: `998-Other` 5
- `obj_desc`: `Other` 5
- `notation`: `Loss of tree cover` 5
- `det_method`: `Photo-interpretation` 5
- `dmg_src_name`: `WorldView-3` 3; `Legion` 2

`notation` = `Loss of tree cover` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2026/emsr930/emsr930-observed-event/emsr930-observed-event.parquet')
WHERE "notation" = 'Loss of tree cover'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR930](../README.md).
- AOI outlines: `aoi_number` joins [emsr930-analysis-extent](../emsr930-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR930' selects these rows.
