# emsr898-observed-event: agent guide

EMSR898, Wildfire in La Mierla, Spain (Spain), activated 2026-07-20. AOIs: 01 La Mierla, 02 Selas.

Layers `observedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR898_AOI01_DEL_MONIT01_v1.zip`, `EMSR898_AOI01_DEL_MONIT02_v1.zip`, `EMSR898_AOI01_DEL_MONIT03_v2.zip`, `EMSR898_AOI01_DEL_PRODUCT_v1.zip`, `EMSR898_AOI01_GRA_PRODUCT_v1.zip`, `EMSR898_AOI02_DEL_MONIT01_v1.zip`, `EMSR898_AOI02_DEL_PRODUCT_v1.zip`, `EMSR898_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 22,176; `observedEventP` 233; `observedEventL` 33
- `product_type`: `GRA` 17,341; `DEL` 5,101
- `event_type`: `8-Wildfire` 22,442
- `obj_desc`: `Forest Fire` 22,442
- `notation`: `Burnt area` 22,176; `Active Flames` 233; `Fire Fronts` 33
- `det_method`: `Semi-automatic extraction` 22,167; `Photo-interpretation` 275
- `dmg_src_name`: `Legion` 19,764; `Sentinel-2` 1,405; `PlanetScope` 1,155; `Pleiades-1A-1B` 118

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr898/emsr898-observed-event/emsr898-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR898](../README.md).
- AOI outlines: `aoi_number` joins [emsr898-analysis-extent](../emsr898-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR898' selects these rows.
