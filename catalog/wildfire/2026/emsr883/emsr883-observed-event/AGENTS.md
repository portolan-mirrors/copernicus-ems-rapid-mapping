# emsr883-observed-event: agent guide

EMSR883, Wildfire in Greenland (Greenland, Denmark), activated 2026-06-16. AOIs: 01 Sisimiut.

Layers `observedEventA`, `observedEventP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR883_AOI01_DEL_PRODUCT_v1.zip`, `EMSR883_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 2; `observedEventP` 2
- `product_type`: `DEL` 3; `GRA` 1
- `event_type`: `8-Wildfire` 4
- `obj_desc`: `Forest Fire` 4
- `notation`: `Burnt area` 2; `Active Flames` 2
- `det_method`: `Semi-automatic extraction` 2; `Photo-interpretation` 2
- `dmg_src_name`: `Sentinel-2` 4

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr883/emsr883-observed-event/emsr883-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR883](../README.md).
- AOI outlines: `aoi_number` joins [emsr883-analysis-extent](../emsr883-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR883' selects these rows.
