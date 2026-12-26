# emsr671-observed-event: agent guide

EMSR671, Wildfire in La Palma, Spain (Spain), activated 2023-07-15. AOIs: 01 Puntagorda.

Layers `observedEventA`, `observedEventP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR671_AOI01_DEL_MONIT01_v2.zip`, `EMSR671_AOI01_DEL_PRODUCT_v2.zip`, `EMSR671_AOI01_FEP_PRODUCT_v1.zip`, `EMSR671_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 13; `observedEventP` 1
- `product_type`: `GRA` 7; `DEL` 6; `FEP` 1
- `event_type`: `8-Wildfire` 14
- `obj_desc`: `Forest Fire` 14
- `notation`: `Burnt area` 13; `Active Flames` 1
- `det_method`: `Photo-interpretation` 13; `Semi-automatic extraction` 1
- `dmg_src_name`: `Pleiades-1A-1B` 13; `Sentinel-3` 1

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr671/emsr671-observed-event/emsr671-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR671](../README.md).
- AOI outlines: `aoi_number` joins [emsr671-analysis-extent](../emsr671-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR671' selects these rows.
