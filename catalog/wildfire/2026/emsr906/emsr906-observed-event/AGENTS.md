# emsr906-observed-event: agent guide

EMSR906, Wildfires in Province of Leon, Spain (Spain), activated 2026-07-27. AOIs: 01 Castropodame, 02 Murias-de-Ponjos.

Layers `observedEventA`, `previousObservedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR906_AOI01_GRA_PRODUCT_v1.zip`, `EMSR906_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 812; `previousObservedEventA` 4
- `product_type`: `GRA` 816
- `event_type`: `8-Wildfire` 816
- `obj_desc`: `Forest Fire` 816
- `notation`: `Burnt area` 812; `Previous burnt area` 4
- `det_method`: `Semi-automatic extraction` 816
- `dmg_src_name`: `Legion` 727; `SPOT-6-7` 85; `Sentinel-2` 4

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr906/emsr906-observed-event/emsr906-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR906](../README.md).
- AOI outlines: `aoi_number` joins [emsr906-analysis-extent](../emsr906-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR906' selects these rows.
