# emsr870-observed-event: agent guide

EMSR870, Flood in Ecuador (Ecuador), activated 2026-03-11. AOIs: 05 La Selva, 08 Montalvo, 10 Pedro Carbo, 13 Babahoyo.

Layers `floodDepthA`, `observedEventA`, `modelledEventA`, `maximumFloodExtentA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR870_AOI05_DEL_MONIT01_v1.zip`, `EMSR870_AOI05_DEL_PRODUCT_v1.zip`, `EMSR870_AOI08_DEL_MONIT01_v1.zip`, `EMSR870_AOI08_DEL_PRODUCT_v2.zip`, `EMSR870_AOI10_DEL_MONIT01_v1.zip`, `EMSR870_AOI10_DEL_PRODUCT_v1.zip`, `EMSR870_AOI13_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 1,441; `observedEventA` 1,153; `modelledEventA` 853; `maximumFloodExtentA` 542
- `product_type`: `DEL` 3,428; `GRA` 561
- `event_type`: `5-Flood` 2,548; `<null>` 1,441
- `obj_desc`: `Riverine flood` 2,456; `Estimated Flood Depth` 1,441; `Flash flood` 92
- `notation`: `Flooded area` 2,006; `<null>` 1,441; `Maximum flood extent` 542
- `det_method`: `Modelling` 2,836; `Semi-automatic extraction` 1,153
- `dmg_src_name`: `Not Applicable` 2,836; `Sentinel-1` 592; `Legion` 561
- `value`: `<null>` 2,548; `Below 0.50` 1,082; `0.50 to 1.00` 272; `1.00 to 2.00` 68; `2.00 to 4.00` 19

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr870/emsr870-observed-event/emsr870-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR870](../README.md).
- AOI outlines: `aoi_number` joins [emsr870-analysis-extent](../emsr870-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR870' selects these rows.
