# emsr688-observed-event: agent guide

EMSR688, Wildfire in Euboea Island, Greece (Greece), activated 2023-08-22. AOIs: 01 Pissonas.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR688_AOI01_DEL_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `observedEventA` 2
- `product_type`: `DEL` 2
- `event_type`: `8-Wildfire` 2
- `obj_desc`: `Forest Fire` 2
- `notation`: `Burnt area` 2
- `det_method`: `Photo-interpretation` 2
- `dmg_src_name`: `GeoEye-1` 2

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr688/emsr688-observed-event/emsr688-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR688](../README.md).
- AOI outlines: `aoi_number` joins [emsr688-analysis-extent](../emsr688-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR688' selects these rows.
