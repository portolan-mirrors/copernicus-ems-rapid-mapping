# emsr741-observed-event: agent guide

EMSR741, Oil Spill in Manila Bay, Philippines (Philippines), activated 2024-07-25. AOIs: 01 Manila Bay.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR741_AOI01_DEL_MONIT01_v4.zip`, `EMSR741_AOI01_DEL_MONIT02_v3.zip`, `EMSR741_AOI01_DEL_MONIT05_v1.zip`, `EMSR741_AOI01_DEL_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `observedEventA` 72
- `product_type`: `DEL` 72
- `event_type`: `998-Other` 72
- `obj_desc`: `Other` 72
- `notation`: `Oil Spill` 72
- `det_method`: `Photo-interpretation` 72
- `dmg_src_name`: `Sentinel-1` 37; `TerraSAR-X` 17; `PAZ-1` 14; `RADARSAT-2` 4

`notation` = `Oil Spill` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/other/emsr741/emsr741-observed-event/emsr741-observed-event.parquet')
WHERE "notation" = 'Oil Spill'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR741](../README.md).
- AOI outlines: `aoi_number` joins [emsr741-analysis-extent](../emsr741-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../combined/observed-events/README.md); `activation` = 'EMSR741' selects these rows.
