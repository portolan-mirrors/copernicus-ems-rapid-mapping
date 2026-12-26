# emsr738-observed-event: agent guide

EMSR738, Wildfire in Bulgaria (Bulgaria), activated 2024-07-18. AOIs: 01 Gorska Polyana.

Layers `observedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR738_AOI01_DEL_MONIT01_v2.zip`, `EMSR738_AOI01_DEL_MONIT02_v2.zip`, `EMSR738_AOI01_DEL_PRODUCT_v2.zip`, `EMSR738_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `observedEventA` 117; `observedEventP` 94; `observedEventL` 30
- `product_type`: `DEL` 201; `GRA` 40
- `event_type`: `8-Wildfire` 241
- `obj_desc`: `Forest Fire` 241
- `notation`: `Burnt area` 117; `Active Flames` 94; `Fire Fronts` 30
- `det_method`: `Photo-interpretation` 241
- `dmg_src_name`: `WorldView-3` 99; `GeoEye-1` 98; `Sentinel-2` 44

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr738/emsr738-observed-event/emsr738-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR738](../README.md).
- AOI outlines: `aoi_number` joins [emsr738-analysis-extent](../emsr738-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR738' selects these rows.
