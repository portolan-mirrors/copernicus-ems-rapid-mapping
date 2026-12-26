# emsr905-observed-event: agent guide

EMSR905, Wildfires in Plana Baixa, Spain (Spain), activated 2026-07-26. AOIs: 01 Artana.

Layers `observedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR905_AOI01_DEL_MONIT01_v1.zip`, `EMSR905_AOI01_DEL_MONIT02_v1.zip`, `EMSR905_AOI01_DEL_MONIT03_v1.zip`, `EMSR905_AOI01_DEL_MONIT04_v1.zip`, `EMSR905_AOI01_DEL_PRODUCT_v1.zip`, `EMSR905_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `observedEventA` 4,794; `observedEventP` 80; `observedEventL` 23
- `product_type`: `DEL` 4,495; `GRA` 402
- `event_type`: `8-Wildfire` 4,897
- `obj_desc`: `Forest Fire` 4,897
- `notation`: `Burnt area` 4,794; `Active Flames` 80; `Fire Fronts` 23
- `det_method`: `Semi-automatic extraction` 4,794; `Photo-interpretation` 103
- `dmg_src_name`: `Legion` 1,696; `WorldView-2` 1,260; `SPOT-6-7` 1,007; `Sentinel-2` 934

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr905/emsr905-observed-event/emsr905-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR905](../README.md).
- AOI outlines: `aoi_number` joins [emsr905-analysis-extent](../emsr905-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR905' selects these rows.
