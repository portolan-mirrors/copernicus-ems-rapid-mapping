# emsr713-observed-event: agent guide

EMSR713, Flood in Saarland region,  Germany (Germany), activated 2024-01-03. AOIs: 01 Prims River.

Layers `waterDepthA`, `waterExtentA`, `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR713_AOI01_DEL_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `waterDepthA` 417; `waterExtentA` 84; `observedEventA` 55
- `product_type`: `DEL` 556
- `event_type`: `<null>` 501; `5-Flood` 55
- `obj_desc`: `Water Depth` 417; `Water Extent` 84; `Riverine flood` 55
- `notation`: `<null>` 417; `997` 84; `Flooded area` 55
- `det_method`: `Semi-automatic extraction` 556
- `dmg_src_name`: `Not Applicable` 501; `Sentinel-1` 55
- `value`: `0.15 - 0.50` 170; `<null>` 139; `1.00 - 2.00` 112; `0.50 - 1.00` 110; `2.00 - 4.00` 21; `4.00 - 6.00` 4

`notation` = `997` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr713/emsr713-observed-event/emsr713-observed-event.parquet')
WHERE "notation" = '997'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR713](../README.md).
- AOI outlines: `aoi_number` joins [emsr713-analysis-extent](../emsr713-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR713' selects these rows.
