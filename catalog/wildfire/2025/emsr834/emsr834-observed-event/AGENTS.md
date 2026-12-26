# emsr834-observed-event: agent guide

EMSR834, Wildfire in Chios, Greece (Greece), activated 2025-08-12. AOIs: 01 Volissos.

Layers `observedEventA`, `observedEventP`, `observedEventL`, `previousObservedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR834_AOI01_DEL_MONIT01_v1.zip`, `EMSR834_AOI01_DEL_MONIT02_v2.zip`, `EMSR834_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 1,310; `observedEventP` 42; `observedEventL` 27; `previousObservedEventA` 8
- `product_type`: `DEL` 1,387
- `event_type`: `8-Wildfire` 1,387
- `obj_desc`: `Forest Fire` 1,387
- `notation`: `Burnt area` 1,310; `Active Flames` 42; `Fire Fronts` 27; `Previous burnt area` 8
- `det_method`: `Semi-automatic extraction` 1,318; `Photo-interpretation` 69
- `dmg_src_name`: `Legion` 506; `Pleiades-1A-1B` 479; `GeoEye-1` 394; `Sentinel-2` 8

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr834/emsr834-observed-event/emsr834-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR834](../README.md).
- AOI outlines: `aoi_number` joins [emsr834-analysis-extent](../emsr834-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR834' selects these rows.
