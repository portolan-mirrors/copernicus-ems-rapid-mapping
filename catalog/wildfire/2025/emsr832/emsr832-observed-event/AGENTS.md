# emsr832-observed-event: agent guide

EMSR832, Wildfires in Zakynthos island, Greece. (Greece), activated 2025-08-12. AOIs: 01 Zakynthos Island.

Layers `observedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR832_AOI01_DEL_MONIT01_v1.zip`, `EMSR832_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 22; `observedEventP` 15; `observedEventL` 2
- `product_type`: `DEL` 39
- `event_type`: `8-Wildfire` 39
- `obj_desc`: `Forest Fire` 39
- `notation`: `Burnt area` 22; `Active Flames` 15; `Fire Fronts` 2
- `det_method`: `Semi-automatic extraction` 22; `Photo-interpretation` 17
- `dmg_src_name`: `GeoSat-2` 39

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr832/emsr832-observed-event/emsr832-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR832](../README.md).
- AOI outlines: `aoi_number` joins [emsr832-analysis-extent](../emsr832-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR832' selects these rows.
