# emsr721-observed-event: agent guide

EMSR721, Flood in Lombardy, Italy (Italy), activated 2024-05-16. AOIs: 01 Gorgonzola.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR721_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `observedEventA` 222
- `product_type`: `GRA` 222
- `event_type`: `5-Flood` 222
- `obj_desc`: `Riverine flood` 222
- `notation`: `Flooded area` 126; `Flood trace` 96
- `det_method`: `Semi-automatic extraction` 222
- `dmg_src_name`: `Pleiades-1A-1B` 193; `GeoEye-1` 29

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr721/emsr721-observed-event/emsr721-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR721](../README.md).
- AOI outlines: `aoi_number` joins [emsr721-analysis-extent](../emsr721-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR721' selects these rows.
