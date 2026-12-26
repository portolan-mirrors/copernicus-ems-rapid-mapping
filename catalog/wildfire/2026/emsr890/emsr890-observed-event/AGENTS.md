# emsr890-observed-event: agent guide

EMSR890, Wildfire in Diois, France (France), activated 2026-07-07. AOIs: 01 Die.

Layers `observedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR890_AOI01_DEL_MONIT01_v1.zip`, `EMSR890_AOI01_DEL_MONIT02_v1.zip`, `EMSR890_AOI01_DEL_MONIT03_v2.zip`, `EMSR890_AOI01_DEL_PRODUCT_v2.zip`, `EMSR890_AOI01_FEP_PRODUCT_v2.zip`, `EMSR890_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 608; `observedEventP` 87; `observedEventL` 19
- `product_type`: `DEL` 466; `GRA` 241; `FEP` 7
- `event_type`: `8-Wildfire` 714
- `obj_desc`: `Forest Fire` 714
- `notation`: `Burnt area` 608; `Active Flames` 87; `Fire Fronts` 19
- `det_method`: `Semi-automatic extraction` 367; `Photo-interpretation` 347
- `dmg_src_name`: `Legion` 373; `Sentinel-2` 220; `GeoSat-2` 121

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr890/emsr890-observed-event/emsr890-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR890](../README.md).
- AOI outlines: `aoi_number` joins [emsr890-analysis-extent](../emsr890-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR890' selects these rows.
