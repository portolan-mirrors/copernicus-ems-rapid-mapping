# emsr931-observed-event: agent guide

EMSR931, Wildfire in Island of Brac, Croatia (Croatia), activated 2026-09-12. AOIs: 01 Podhume.

Layers `observedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR931_AOI01_DEL_MONIT01_v1.zip`, `EMSR931_AOI01_DEL_PRODUCT_v1.zip`, `EMSR931_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 1,086; `observedEventP` 75; `observedEventL` 16
- `product_type`: `DEL` 747; `GRA` 430
- `event_type`: `8-Wildfire` 1,177
- `obj_desc`: `Forest Fire` 1,177
- `notation`: `Burnt area` 1,086; `Active Flames` 75; `Fire Fronts` 16
- `det_method`: `Semi-automatic extraction` 1,085; `Photo-interpretation` 92
- `dmg_src_name`: `Legion` 739; `WorldView-3` 429; `Sentinel-2` 9

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr931/emsr931-observed-event/emsr931-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR931](../README.md).
- AOI outlines: `aoi_number` joins [emsr931-analysis-extent](../emsr931-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR931' selects these rows.
