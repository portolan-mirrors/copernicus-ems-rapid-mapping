# emsr907-observed-event: agent guide

EMSR907, Wildfires in Crete Island, Greece (Greece), activated 2026-07-30. AOIs: 01 Agia Galini.

Layers `observedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR907_AOI01_DEL_PRODUCT_v1.zip`, `EMSR907_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 343; `observedEventP` 26; `observedEventL` 14
- `product_type`: `GRA` 250; `DEL` 133
- `event_type`: `8-Wildfire` 383
- `obj_desc`: `Forest Fire` 383
- `notation`: `Burnt area` 343; `Active Flames` 26; `Fire Fronts` 14
- `det_method`: `Semi-automatic extraction` 343; `Photo-interpretation` 40
- `dmg_src_name`: `WorldView-3` 250; `Sentinel-2` 133

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr907/emsr907-observed-event/emsr907-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR907](../README.md).
- AOI outlines: `aoi_number` joins [emsr907-analysis-extent](../emsr907-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR907' selects these rows.
