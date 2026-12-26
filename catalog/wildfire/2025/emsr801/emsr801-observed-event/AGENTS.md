# emsr801-observed-event: agent guide

EMSR801, Wildfire in Poland (Poland), activated 2025-04-20. AOIs: 01 Biebrza National Park.

Layers `observedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR801_AOI01_DEL_MONIT01_v1.zip`, `EMSR801_AOI01_DEL_MONIT02_v1.zip`, `EMSR801_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 21; `observedEventP` 10; `observedEventL` 1
- `product_type`: `DEL` 32
- `event_type`: `8-Wildfire` 32
- `obj_desc`: `Land fire: Brush, bush, Pasture` 32
- `notation`: `Burnt area` 21; `Active Flames` 10; `Fire Fronts` 1
- `det_method`: `Semi-automatic extraction` 27; `Photo-interpretation` 5
- `dmg_src_name`: `Pleiades Neo` 16; `WorldView-3` 14; `Sentinel-2` 2

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr801/emsr801-observed-event/emsr801-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR801](../README.md).
- AOI outlines: `aoi_number` joins [emsr801-analysis-extent](../emsr801-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR801' selects these rows.
