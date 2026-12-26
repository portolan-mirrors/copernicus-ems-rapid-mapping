# emsr734-observed-event: agent guide

EMSR734, Tropical Cyclone BERYL-24, Caribbean and Central America. (Mexico, Saint Vincent and the Grenadines, Grenada, Barbados, Jamaica), activated 2024-07-01. AOIs: 09 Bequia, 17 Campeche.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR734_AOI09_GRA_PRODUCT_v2.zip`, `EMSR734_AOI17_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 41
- `product_type`: `GRA` 41
- `event_type`: `5-Flood` 41
- `obj_desc`: `Flash flood` 41
- `notation`: `Flooded area` 35; `Flood trace` 6
- `det_method`: `Photo-interpretation` 41
- `dmg_src_name`: `GeoEye-1` 34; `Pleiades-1A-1B` 7

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr734/emsr734-observed-event/emsr734-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR734](../README.md).
- AOI outlines: `aoi_number` joins [emsr734-analysis-extent](../emsr734-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR734' selects these rows.
