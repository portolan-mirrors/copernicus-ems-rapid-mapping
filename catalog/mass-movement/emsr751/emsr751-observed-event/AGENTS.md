# emsr751-observed-event: agent guide

EMSR751, Mass movement in Campania Region, Italy (Italy), activated 2024-09-01. AOIs: 01 San Felice a Cancello.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR751_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 26
- `product_type`: `GRA` 26
- `event_type`: `6-Mass Movement` 26
- `obj_desc`: `Mudflow` 18; `Landslide` 8
- `notation`: `Not Applicable` 26
- `det_method`: `Photo-interpretation` 26
- `dmg_src_name`: `Pleiades-1A-1B` 26

`notation` = `Not Applicable` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/mass-movement/emsr751/emsr751-observed-event/emsr751-observed-event.parquet')
WHERE "notation" = 'Not Applicable'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR751](../README.md).
- AOI outlines: `aoi_number` joins [emsr751-analysis-extent](../emsr751-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../combined/observed-events/README.md); `activation` = 'EMSR751' selects these rows.
