# emsr940-observed-event: agent guide

EMSR940, Flood in Maldives (Maldives), activated 2026-12-12. AOIs: 02 Fonadhoo.

Layers `observedEventA`, `floodDepthA`, `modelledEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR940_AOI02_DEL_PRODUCT_v3.zip`.

Rows by value:

- `source_layer`: `observedEventA` 32; `floodDepthA` 4; `modelledEventA` 4
- `product_type`: `DEL` 40
- `event_type`: `5-Flood` 36; `<null>` 4
- `obj_desc`: `Coastal flood` 36; `Estimated Flood Depth` 4
- `notation`: `Flood trace` 26; `Flooded area` 10; `<null>` 4
- `det_method`: `Semi-automatic extraction` 36; `Modelling` 4
- `dmg_src_name`: `Sentinel-2` 32; `Not Applicable` 8
- `value`: `<null>` 36; `Below 0.50` 4

`notation` = `Flood trace` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr940/emsr940-observed-event/emsr940-observed-event.parquet')
WHERE "notation" = 'Flood trace'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR940](../README.md).
- AOI outlines: `aoi_number` joins [emsr940-analysis-extent](../emsr940-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR940' selects these rows.
