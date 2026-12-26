# emsr901-observed-event: agent guide

EMSR901, Wildfire in Primstal, Germany (Germany), activated 2026-07-23. AOIs: 01 Primstal.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR901_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 1
- `product_type`: `DEL` 1
- `event_type`: `8-Wildfire` 1
- `obj_desc`: `Forest Fire` 1
- `notation`: `Burnt area` 1
- `det_method`: `Semi-automatic extraction` 1
- `dmg_src_name`: `Sentinel-2` 1

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr901/emsr901-observed-event/emsr901-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR901](../README.md).
- AOI outlines: `aoi_number` joins [emsr901-analysis-extent](../emsr901-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR901' selects these rows.
