# emsr808-observed-event: agent guide

EMSR808, Storm in Gironde Coast, France (France), activated 2025-06-27. AOIs: 01 Lacanau, 03 Carcans, 04 Sainte Helene, 05 Le Porge, 07 Gujan Mestras.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR808_AOI01_DEL_PRODUCT_v1.zip`, `EMSR808_AOI03_GRA_PRODUCT_v1.zip`, `EMSR808_AOI04_GRA_PRODUCT_v1.zip`, `EMSR808_AOI05_GRA_PRODUCT_v1.zip`, `EMSR808_AOI07_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 243
- `product_type`: `GRA` 207; `DEL` 36
- `event_type`: `998-Other` 243
- `obj_desc`: `Other` 243
- `notation`: `Loss of tree cover` 243
- `det_method`: `Photo-interpretation` 243
- `dmg_src_name`: `Pleiades Neo` 91; `Legion` 86; `SPOT-6-7` 36; `GeoEye-1` 30

`notation` = `Loss of tree cover` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2025/emsr808/emsr808-observed-event/emsr808-observed-event.parquet')
WHERE "notation" = 'Loss of tree cover'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR808](../README.md).
- AOI outlines: `aoi_number` joins [emsr808-analysis-extent](../emsr808-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR808' selects these rows.
