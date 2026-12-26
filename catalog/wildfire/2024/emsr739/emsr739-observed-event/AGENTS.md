# emsr739-observed-event: agent guide

EMSR739, Wildfires in Slovenia (Slovenia), activated 2024-07-18. AOIs: 01 Lipa.

Layers `observedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR739_AOI01_DEL_PRODUCT_v1.zip`, `EMSR739_AOI01_FEP_PRODUCT_v2.zip`, `EMSR739_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 7; `observedEventP` 7; `observedEventL` 4
- `product_type`: `DEL` 13; `GRA` 4; `FEP` 1
- `event_type`: `8-Wildfire` 18
- `obj_desc`: `Forest Fire` 18
- `notation`: `Burnt area` 7; `Active Flames` 7; `Fire Fronts` 4
- `det_method`: `Photo-interpretation` 18
- `dmg_src_name`: `Sentinel-2` 13; `Pleiades-1A-1B` 4; `Sentinel-3` 1

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr739/emsr739-observed-event/emsr739-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR739](../README.md).
- AOI outlines: `aoi_number` joins [emsr739-analysis-extent](../emsr739-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR739' selects these rows.
