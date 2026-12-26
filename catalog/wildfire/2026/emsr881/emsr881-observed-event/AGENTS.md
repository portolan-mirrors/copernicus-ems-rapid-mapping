# emsr881-observed-event: agent guide

EMSR881, Forest fire in Huelva, Spain (Spain), activated 2026-06-10. AOIs: 01 Gibraleon.

Layers `observedEventA`, `observedEventP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR881_AOI01_DEL_PRODUCT_v1.zip`, `EMSR881_AOI01_FEP_PRODUCT_v1.zip`, `EMSR881_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `observedEventA` 526; `observedEventP` 18
- `product_type`: `GRA` 437; `DEL` 91; `FEP` 16
- `event_type`: `8-Wildfire` 544
- `obj_desc`: `Forest Fire` 544
- `notation`: `Burnt area` 526; `Active Flames` 18
- `det_method`: `Semi-automatic extraction` 526; `Photo-interpretation` 18
- `dmg_src_name`: `Legion` 437; `Sentinel-2` 107

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr881/emsr881-observed-event/emsr881-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR881](../README.md).
- AOI outlines: `aoi_number` joins [emsr881-analysis-extent](../emsr881-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR881' selects these rows.
