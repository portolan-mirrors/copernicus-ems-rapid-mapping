# emsr790-observed-event: agent guide

EMSR790, Storm in La Reunion, France (France), activated 2025-02-27. AOIs: 02 Saint Denis.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR790_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 105
- `product_type`: `GRA` 105
- `event_type`: `5-Flood` 92; `6-Mass Movement` 8; `3-Storm` 5
- `obj_desc`: `Flash flood` 92; `Landslide` 8; `Tropical Cyclone, Hurricane, Typhoon` 5
- `notation`: `Flood trace` 92; `Not Applicable` 13
- `det_method`: `Photo-interpretation` 105
- `dmg_src_name`: `WorldView-3` 105

`notation` = `Flood trace` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2025/emsr790/emsr790-observed-event/emsr790-observed-event.parquet')
WHERE "notation" = 'Flood trace'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR790](../README.md).
- AOI outlines: `aoi_number` joins [emsr790-analysis-extent](../emsr790-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR790' selects these rows.
