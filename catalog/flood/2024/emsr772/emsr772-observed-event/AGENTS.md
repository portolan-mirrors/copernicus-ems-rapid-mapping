# emsr772-observed-event: agent guide

EMSR772, Flood in Cameroon (Cameroon), activated 2024-10-25. AOIs: 01 Yagoua, 02 Makari, 03 Waza.

Layers `floodDepthA`, `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR772_AOI01_DEL_PRODUCT_v2.zip`, `EMSR772_AOI02_DEL_PRODUCT_v1.zip`, `EMSR772_AOI03_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 19,650; `observedEventA` 15,234
- `product_type`: `DEL` 34,884
- `event_type`: `<null>` 19,650; `5-Flood` 15,234
- `obj_desc`: `Estimated Flood Depth` 19,650; `Riverine flood` 15,234
- `notation`: `<null>` 19,650; `Flooded area` 15,186; `Flood trace` 48
- `det_method`: `Semi-automatic extraction` 34,836; `Photo-interpretation` 48
- `dmg_src_name`: `Not Applicable` 19,650; `Sentinel-2` 15,234
- `value`: `Below 0.50` 16,161; `<null>` 15,234; `0.50 - 1.00` 1,422; `2.00 - 4.00` 1,123; `1.00 - 2.00` 819; `4.00 - 6.00` 125

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr772/emsr772-observed-event/emsr772-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR772](../README.md).
- AOI outlines: `aoi_number` joins [emsr772-analysis-extent](../emsr772-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR772' selects these rows.
