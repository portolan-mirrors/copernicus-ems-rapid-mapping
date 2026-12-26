# emsr927-observed-event: agent guide

EMSR927, Flood in Nepal (Nepal), activated 2026-08-26. AOIs: 01 Syapru Besi, 02 Timure, 03 Bidur, 05 Phosretar.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR927_AOI01_GRA_PRODUCT_v1.zip`, `EMSR927_AOI02_GRA_PRODUCT_v2.zip`, `EMSR927_AOI03_GRA_MONIT01_v1.zip`, `EMSR927_AOI03_GRA_PRODUCT_v1.zip`, `EMSR927_AOI05_GRA_MONIT01_v2.zip`, `EMSR927_AOI05_GRA_PRODUCT_v3.zip`.

Rows by value:

- `source_layer`: `observedEventA` 60
- `product_type`: `GRA` 60
- `event_type`: `6-Mass Movement` 60
- `obj_desc`: `Landslide` 60
- `notation`: `Not Applicable` 60
- `det_method`: `Photo-interpretation` 60
- `dmg_src_name`: `Pleiades Neo` 37; `Legion` 9; `Pleiades-1A-1B` 6; `RESURSP` 5; `ALOS` 2; `WorldView-3` 1

`notation` = `Not Applicable` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr927/emsr927-observed-event/emsr927-observed-event.parquet')
WHERE "notation" = 'Not Applicable'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR927](../README.md).
- AOI outlines: `aoi_number` joins [emsr927-analysis-extent](../emsr927-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR927' selects these rows.
