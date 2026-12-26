# emsr887-observed-event: agent guide

EMSR887, Wildfire in Congosto, Spain (Spain), activated 2026-07-03. AOIs: 01 Congosto.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR887_AOI01_DEL_PRODUCT_v1.zip`, `EMSR887_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 145
- `product_type`: `GRA` 116; `DEL` 29
- `event_type`: `8-Wildfire` 145
- `obj_desc`: `Forest Fire` 145
- `notation`: `Burnt area` 145
- `det_method`: `Semi-automatic extraction` 145
- `dmg_src_name`: `Legion` 116; `Sentinel-2` 29

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr887/emsr887-observed-event/emsr887-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR887](../README.md).
- AOI outlines: `aoi_number` joins [emsr887-analysis-extent](../emsr887-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR887' selects these rows.
