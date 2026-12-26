# emsr895-observed-event: agent guide

EMSR895, Wildfire in Glenmore, United Kingdom (United Kingdom), activated 2026-07-15. AOIs: 01 Glenmore.

Layers `observedEventL`, `observedEventP`, `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR895_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventL` 9; `observedEventP` 4; `observedEventA` 2
- `product_type`: `DEL` 15
- `event_type`: `8-Wildfire` 15
- `obj_desc`: `Forest Fire` 15
- `notation`: `Fire Fronts` 9; `Active Flames` 4; `Burnt area` 2
- `det_method`: `Photo-interpretation` 13; `Semi-automatic extraction` 2
- `dmg_src_name`: `SPOT-6-7` 15

`notation` = `Fire Fronts` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr895/emsr895-observed-event/emsr895-observed-event.parquet')
WHERE "notation" = 'Fire Fronts'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR895](../README.md).
- AOI outlines: `aoi_number` joins [emsr895-analysis-extent](../emsr895-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR895' selects these rows.
