# emsr839-observed-event: agent guide

EMSR839, Earthquake in Afghanistan (Afghanistan), activated 2025-09-01. AOIs: 12 Surdan park.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR839_AOI12_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `observedEventA` 104
- `product_type`: `GRA` 104
- `event_type`: `6-Mass Movement` 104
- `obj_desc`: `Landslide` 104
- `notation`: `Not Applicable` 104
- `det_method`: `Photo-interpretation` 104
- `dmg_src_name`: `WorldView-2` 104

`notation` = `Not Applicable` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr839/emsr839-observed-event/emsr839-observed-event.parquet')
WHERE "notation" = 'Not Applicable'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR839](../README.md).
- AOI outlines: `aoi_number` joins [emsr839-analysis-extent](../emsr839-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../combined/observed-events/README.md); `activation` = 'EMSR839' selects these rows.
