# emsr937-observed-event: agent guide

EMSR937, Mass Movement in Manteigas, Portugal (Portugal), activated 2026-11-20. AOIs: 01 Manteigas.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR937_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 10
- `product_type`: `GRA` 10
- `event_type`: `6-Mass Movement` 7; `5-Flood` 3
- `obj_desc`: `Mudflow` 7; `Flash flood` 3
- `notation`: `Not Applicable` 7; `Flood trace` 3
- `det_method`: `Photo-interpretation` 10
- `dmg_src_name`: `Pleiades Neo` 10

`notation` = `Not Applicable` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/mass-movement/emsr937/emsr937-observed-event/emsr937-observed-event.parquet')
WHERE "notation" = 'Not Applicable'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR937](../README.md).
- AOI outlines: `aoi_number` joins [emsr937-analysis-extent](../emsr937-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../combined/observed-events/README.md); `activation` = 'EMSR937' selects these rows.
