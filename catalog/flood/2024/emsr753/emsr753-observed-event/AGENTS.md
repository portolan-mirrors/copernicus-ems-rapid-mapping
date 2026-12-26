# emsr753-observed-event: agent guide

EMSR753, Flood in Borno, Nigeria (Nigeria), activated 2024-09-10. AOIs: 01 Maiduguri.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR753_AOI01_GRA_MONIT01_v1.zip`, `EMSR753_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 85
- `product_type`: `GRA` 85
- `event_type`: `5-Flood` 85
- `obj_desc`: `Riverine flood` 85
- `notation`: `Flooded area` 85
- `det_method`: `Photo-interpretation` 85
- `dmg_src_name`: `Pleiades-1A-1B` 58; `GeoEye-1` 27

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr753/emsr753-observed-event/emsr753-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR753](../README.md).
- AOI outlines: `aoi_number` joins [emsr753-analysis-extent](../emsr753-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR753' selects these rows.
