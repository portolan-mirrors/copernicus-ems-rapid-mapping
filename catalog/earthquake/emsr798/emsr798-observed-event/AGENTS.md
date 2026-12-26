# emsr798-observed-event: agent guide

EMSR798, Earthquakes in Myanmar (Myanmar), activated 2025-03-28. AOIs: 28 Sinthay River Overview.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR798_AOI28_DEL_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `observedEventA` 37
- `product_type`: `DEL` 37
- `event_type`: `5-Flood` 37
- `obj_desc`: `Flash flood` 37
- `notation`: `Flood trace` 37
- `det_method`: `Semi-automatic extraction` 37
- `dmg_src_name`: `Sentinel-2` 37

`notation` = `Flood trace` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr798/emsr798-observed-event/emsr798-observed-event.parquet')
WHERE "notation" = 'Flood trace'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR798](../README.md).
- AOI outlines: `aoi_number` joins [emsr798-analysis-extent](../emsr798-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../combined/observed-events/README.md); `activation` = 'EMSR798' selects these rows.
