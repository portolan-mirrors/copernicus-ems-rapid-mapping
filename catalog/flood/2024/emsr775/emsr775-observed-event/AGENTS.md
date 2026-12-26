# emsr775-observed-event: agent guide

EMSR775, Flood in Norway (Norway), activated 2024-10-30. AOIs: 11 Viksdalen.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR775_AOI11_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 1
- `product_type`: `DEL` 1
- `event_type`: `6-Mass Movement` 1
- `obj_desc`: `Landslide` 1
- `notation`: `Not Applicable` 1
- `det_method`: `Photo-interpretation` 1
- `dmg_src_name`: `Pleiades-1A-1B` 1

`notation` = `Not Applicable` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr775/emsr775-observed-event/emsr775-observed-event.parquet')
WHERE "notation" = 'Not Applicable'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR775](../README.md).
- AOI outlines: `aoi_number` joins [emsr775-analysis-extent](../emsr775-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR775' selects these rows.
