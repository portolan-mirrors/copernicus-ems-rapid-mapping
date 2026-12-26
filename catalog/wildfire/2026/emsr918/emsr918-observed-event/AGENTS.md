# emsr918-observed-event: agent guide

EMSR918, Wildfire in Central Macedonia, Greece (Greece), activated 2026-08-13. AOIs: 01 Siviri.

Layers `observedEventA`, `observedEventP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR918_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 52; `observedEventP` 2
- `product_type`: `DEL` 54
- `event_type`: `8-Wildfire` 54
- `obj_desc`: `Forest Fire` 54
- `notation`: `Burnt area` 52; `Active Flames` 2
- `det_method`: `Semi-automatic extraction` 52; `Photo-interpretation` 2
- `dmg_src_name`: `Legion` 54

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr918/emsr918-observed-event/emsr918-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR918](../README.md).
- AOI outlines: `aoi_number` joins [emsr918-analysis-extent](../emsr918-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR918' selects these rows.
