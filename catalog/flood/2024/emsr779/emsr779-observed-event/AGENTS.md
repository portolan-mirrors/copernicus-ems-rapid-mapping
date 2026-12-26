# emsr779-observed-event: agent guide

EMSR779, Flood in Cameroon (Cameroon), activated 2024-11-21. AOIs: 01 Yagoua, 02 Makari, 03 Waza.

Layers `floodDepthA`, `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR779_AOI01_DEL_PRODUCT_v1.zip`, `EMSR779_AOI02_DEL_PRODUCT_v2.zip`, `EMSR779_AOI03_DEL_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 20,164; `observedEventA` 7,744
- `product_type`: `DEL` 27,908
- `event_type`: `<null>` 20,164; `5-Flood` 7,744
- `obj_desc`: `Estimated Flood Depth` 20,164; `Riverine flood` 7,744
- `notation`: `<null>` 20,164; `Flooded area` 7,744
- `det_method`: `Semi-automatic extraction` 27,908
- `dmg_src_name`: `Not Applicable` 20,164; `Sentinel-2` 7,744
- `value`: `Below 0.50` 11,020; `<null>` 7,744; `0.50 - 1.00` 4,195; `1.00 - 2.00` 2,143; `4.00 - 6.00` 1,562; `2.00 - 4.00` 1,244

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr779/emsr779-observed-event/emsr779-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR779](../README.md).
- AOI outlines: `aoi_number` joins [emsr779-analysis-extent](../emsr779-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR779' selects these rows.
