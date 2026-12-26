# emsr691-observed-event: agent guide

EMSR691, Landslide in western Slovenia (Slovenia), activated 2023-08-31. AOIs: 01 Pasja Ravan.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR691_AOI01_GRA_MONIT01_v1.zip`, `EMSR691_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `observedEventA` 135
- `product_type`: `GRA` 135
- `event_type`: `6-Mass Movement` 135
- `obj_desc`: `Landslide` 135
- `notation`: `Not Applicable` 135
- `det_method`: `Photo-interpretation` 135
- `dmg_src_name`: `Drone Imagery` 107; `Pleiades-1A-1B` 28

`notation` = `Not Applicable` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/mass-movement/emsr691/emsr691-observed-event/emsr691-observed-event.parquet')
WHERE "notation" = 'Not Applicable'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR691](../README.md).
- AOI outlines: `aoi_number` joins [emsr691-analysis-extent](../emsr691-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../combined/observed-events/README.md); `activation` = 'EMSR691' selects these rows.
