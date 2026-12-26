# emsr800-observed-event: agent guide

EMSR800, Flood in Lombardy - Italy (Italy), activated 2025-04-18. AOIs: 01 San Sebastiano da Po.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR800_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 51
- `product_type`: `GRA` 51
- `event_type`: `5-Flood` 40; `6-Mass Movement` 11
- `obj_desc`: `Riverine flood` 40; `Landslide` 11
- `notation`: `Flooded area` 24; `Flood trace` 16; `Not Applicable` 11
- `det_method`: `Photo-interpretation` 51
- `dmg_src_name`: `Pleiades-1A-1B` 51

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr800/emsr800-observed-event/emsr800-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR800](../README.md).
- AOI outlines: `aoi_number` joins [emsr800-analysis-extent](../emsr800-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR800' selects these rows.
