# emsr897-observed-event: agent guide

EMSR897, Wildfire in Tintwistle, United Kingdom (United Kingdom), activated 2026-07-17. AOIs: 01 Tintwistle Moor.

Layers `observedEventA`, `previousObservedEventA`, `observedEventP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR897_AOI01_DEL_PRODUCT_v1.zip`, `EMSR897_AOI01_FEP_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `observedEventA` 37; `previousObservedEventA` 12; `observedEventP` 5
- `product_type`: `DEL` 40; `FEP` 14
- `event_type`: `8-Wildfire` 54
- `obj_desc`: `Land fire: Brush, bush, Pasture` 54
- `notation`: `Burnt area` 37; `Previous burnt area` 12; `Active Flames` 5
- `det_method`: `Semi-automatic extraction` 49; `Photo-interpretation` 5
- `dmg_src_name`: `WorldView-3` 30; `Sentinel-2` 24

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr897/emsr897-observed-event/emsr897-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR897](../README.md).
- AOI outlines: `aoi_number` joins [emsr897-analysis-extent](../emsr897-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR897' selects these rows.
