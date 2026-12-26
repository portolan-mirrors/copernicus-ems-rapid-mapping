# emsr669-observed-event: agent guide

EMSR669, Wildfire in Germany (Germany), activated 2023-06-12. AOIs: 01 Vielank.

Layers `observedEventP`, `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR669_AOI01_DEL_PRODUCT_v2.zip`, `EMSR669_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `observedEventP` 5; `observedEventA` 2
- `product_type`: `DEL` 6; `GRA` 1
- `event_type`: `8-Wildfire` 7
- `obj_desc`: `Forest Fire` 7
- `notation`: `Active Flames` 5; `Burnt area` 2
- `det_method`: `Photo-interpretation` 7
- `dmg_src_name`: `Pleiades-1A-1B` 7

`notation` = `Active Flames` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr669/emsr669-observed-event/emsr669-observed-event.parquet')
WHERE "notation" = 'Active Flames'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR669](../README.md).
- AOI outlines: `aoi_number` joins [emsr669-analysis-extent](../emsr669-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR669' selects these rows.
