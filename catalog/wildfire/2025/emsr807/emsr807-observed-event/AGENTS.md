# emsr807-observed-event: agent guide

EMSR807, Wildfire in Greece (Greece), activated 2025-06-26. AOIs: 01 Thymari.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR807_AOI01_GRA_MONIT01_v2.zip`, `EMSR807_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 5
- `product_type`: `GRA` 5
- `event_type`: `8-Wildfire` 5
- `obj_desc`: `Land fire: Brush, bush, Pasture` 5
- `notation`: `Burnt area` 5
- `det_method`: `Semi-automatic extraction` 5
- `dmg_src_name`: `SPOT-6-7` 3; `GeoEye-1` 2

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr807/emsr807-observed-event/emsr807-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR807](../README.md).
- AOI outlines: `aoi_number` joins [emsr807-analysis-extent](../emsr807-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR807' selects these rows.
