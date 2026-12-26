# emsr874-observed-event: agent guide

EMSR874, Wildfire in Rhineland-Palatinate, Germany (Germany), activated 2026-05-02. AOIs: 01 Friesenhagen.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR874_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 1
- `product_type`: `GRA` 1
- `event_type`: `8-Wildfire` 1
- `obj_desc`: `Forest Fire` 1
- `notation`: `Burnt area` 1
- `det_method`: `Semi-automatic extraction` 1
- `dmg_src_name`: `Pleiades-1A-1B` 1

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr874/emsr874-observed-event/emsr874-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR874](../README.md).
- AOI outlines: `aoi_number` joins [emsr874-analysis-extent](../emsr874-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR874' selects these rows.
