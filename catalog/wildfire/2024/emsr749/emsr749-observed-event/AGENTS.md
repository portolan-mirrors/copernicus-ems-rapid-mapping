# emsr749-observed-event: agent guide

EMSR749, Wildfire in Kavala, Greece (Greece), activated 2024-08-24. AOIs: 01 Paggaio.

Layers `observedEventP`, `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR749_AOI01_DEL_MONIT01_v1.zip`, `EMSR749_AOI01_DEL_MONIT02_v1.zip`, `EMSR749_AOI01_DEL_MONIT03_v1.zip`, `EMSR749_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventP` 18; `observedEventA` 11
- `product_type`: `DEL` 29
- `event_type`: `8-Wildfire` 29
- `obj_desc`: `Forest Fire` 29
- `notation`: `Active Flames` 18; `Burnt area` 11
- `det_method`: `Photo-interpretation` 29
- `dmg_src_name`: `GeoEye-1` 15; `WorldView-3` 9; `Pleiades-1A-1B` 5

`notation` = `Active Flames` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr749/emsr749-observed-event/emsr749-observed-event.parquet')
WHERE "notation" = 'Active Flames'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR749](../README.md).
- AOI outlines: `aoi_number` joins [emsr749-analysis-extent](../emsr749-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR749' selects these rows.
