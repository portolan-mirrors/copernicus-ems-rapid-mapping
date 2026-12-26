# emsr795-observed-event: agent guide

EMSR795, Flood in Italy (Italy), activated 2025-03-14. AOIs: 02 Sesto Fiorentino, 06 Montelupo.

Layers `floodDepthA`, `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR795_AOI02_DEL_PRODUCT_v2.zip`, `EMSR795_AOI02_GRA_PRODUCT_v1.zip`, `EMSR795_AOI06_DEL_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 1,111; `observedEventA` 560
- `product_type`: `DEL` 1,425; `GRA` 246
- `event_type`: `<null>` 1,111; `5-Flood` 560
- `obj_desc`: `Estimated Flood Depth` 1,111; `Riverine flood` 560
- `notation`: `<null>` 1,111; `Flooded area` 551; `Flood trace` 9
- `det_method`: `Semi-automatic extraction` 1,662; `Photo-interpretation` 9
- `dmg_src_name`: `Not Applicable` 1,111; `Sentinel-1` 314; `Pleiades-1A-1B` 246
- `value`: `<null>` 560; `Below 0.50` 441; `0.50 - 1.00` 441; `1.00 - 2.00` 197; `2.00 - 4.00` 29; `4.00 - 6.00` 3

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr795/emsr795-observed-event/emsr795-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR795](../README.md).
- AOI outlines: `aoi_number` joins [emsr795-analysis-extent](../emsr795-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR795' selects these rows.
