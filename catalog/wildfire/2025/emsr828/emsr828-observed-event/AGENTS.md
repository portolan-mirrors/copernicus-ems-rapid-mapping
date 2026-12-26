# emsr828-observed-event: agent guide

EMSR828, Wildfire in Attica, Greece (Greece), activated 2025-08-08. AOIs: 01 Keratea.

Layers `observedEventA`, `previousObservedEventA`, `observedEventP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR828_AOI01_DEL_MONIT01_v1.zip`, `EMSR828_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 544; `previousObservedEventA` 28; `observedEventP` 1
- `product_type`: `DEL` 573
- `event_type`: `8-Wildfire` 573
- `obj_desc`: `Forest Fire` 573
- `notation`: `Burnt area` 544; `Previous burnt area` 28; `Active Flames` 1
- `det_method`: `Semi-automatic extraction` 572; `Photo-interpretation` 1
- `dmg_src_name`: `Legion` 273; `GeoSat-2` 272; `Sentinel-2` 28

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr828/emsr828-observed-event/emsr828-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR828](../README.md).
- AOI outlines: `aoi_number` joins [emsr828-analysis-extent](../emsr828-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR828' selects these rows.
