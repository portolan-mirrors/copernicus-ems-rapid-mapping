# emsr813-observed-event: agent guide

EMSR813, Flood in Ecuador (Ecuador), activated 2025-07-08. AOIs: 01 Cumbaratza.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR813_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 193
- `product_type`: `GRA` 193
- `event_type`: `5-Flood` 176; `6-Mass Movement` 17
- `obj_desc`: `Riverine flood` 176; `Landslide` 17
- `notation`: `Flooded area` 146; `Flood trace` 30; `Not Applicable` 17
- `det_method`: `Semi-automatic extraction` 146; `Photo-interpretation` 47
- `dmg_src_name`: `Pleiades-1A-1B` 193

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr813/emsr813-observed-event/emsr813-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR813](../README.md).
- AOI outlines: `aoi_number` joins [emsr813-analysis-extent](../emsr813-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR813' selects these rows.
