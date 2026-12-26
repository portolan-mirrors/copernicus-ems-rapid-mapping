# emsr939-observed-event: agent guide

EMSR939, Flood in Manabi, Ecuador (Ecuador), activated 2026-12-07. AOIs: 01 San Vicente.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR939_AOI01_DEL_PRODUCT_v1.zip`, `EMSR939_AOI01_GRA_MONIT01_v1.zip`, `EMSR939_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 2,215
- `product_type`: `GRA` 1,832; `DEL` 383
- `event_type`: `6-Mass Movement` 1,891; `5-Flood` 324
- `obj_desc`: `Landslide` 1,891; `Flash flood` 321; `Riverine flood` 3
- `notation`: `Not Applicable` 1,891; `Flood trace` 324
- `det_method`: `Photo-interpretation` 2,215
- `dmg_src_name`: `WorldView-3` 1,499; `PlanetScope` 383; `Pleiades Neo` 333

`notation` = `Not Applicable` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr939/emsr939-observed-event/emsr939-observed-event.parquet')
WHERE "notation" = 'Not Applicable'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR939](../README.md).
- AOI outlines: `aoi_number` joins [emsr939-analysis-extent](../emsr939-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR939' selects these rows.
