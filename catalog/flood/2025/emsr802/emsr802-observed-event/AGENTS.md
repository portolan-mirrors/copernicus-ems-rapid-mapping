# emsr802-observed-event: agent guide

EMSR802, Flood in Romania (Romania), activated 2025-05-28. AOIs: 01 Ghimbav, 02 Lunca Marcusului, 03 Borosneu Mare.

Layers `floodDepthA`, `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR802_AOI01_DEL_PRODUCT_v1.zip`, `EMSR802_AOI02_DEL_PRODUCT_v1.zip`, `EMSR802_AOI03_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 563; `observedEventA` 284
- `product_type`: `DEL` 847
- `event_type`: `<null>` 563; `5-Flood` 284
- `obj_desc`: `Estimated Flood Depth` 563; `Riverine flood` 284
- `notation`: `<null>` 563; `Flooded area` 284
- `det_method`: `Semi-automatic extraction` 847
- `dmg_src_name`: `Not Applicable` 563; `Sentinel-1` 284
- `value`: `Below 0.50` 351; `<null>` 284; `0.50 - 1.00` 104; `2.00 - 4.00` 81; `1.00 - 2.00` 27

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr802/emsr802-observed-event/emsr802-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR802](../README.md).
- AOI outlines: `aoi_number` joins [emsr802-analysis-extent](../emsr802-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR802' selects these rows.
