# emsr676-observed-event: agent guide

EMSR676, Wildfire in Aigio, Peloponnese, Greece (Greece), activated 2023-07-24. AOIs: 01 Aigio.

Layers `observedEventA`, `observedEventP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR676_AOI01_DEL_PRODUCT_v1.zip`, `EMSR676_AOI01_FEP_PRODUCT_v1.zip`, `EMSR676_AOI01_GRA_MONIT01_v1.zip`, `EMSR676_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 15; `observedEventP` 1
- `product_type`: `GRA` 9; `DEL` 6; `FEP` 1
- `event_type`: `8-Wildfire` 16
- `obj_desc`: `Forest Fire` 16
- `notation`: `Burnt area` 15; `Active Flames` 1
- `det_method`: `Photo-interpretation` 16
- `dmg_src_name`: `Sentinel-2` 6; `Pleiades-1A-1B` 5; `SPOT-6-7` 4; `Sentinel-3` 1

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr676/emsr676-observed-event/emsr676-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR676](../README.md).
- AOI outlines: `aoi_number` joins [emsr676-analysis-extent](../emsr676-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR676' selects these rows.
