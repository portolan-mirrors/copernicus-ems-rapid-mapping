# emsr662-observed-event: agent guide

EMSR662, Flood in Uganda (Uganda), activated 2023-05-15. AOIs: 01 Nkozi.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR662_AOI01_DEL_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `observedEventA` 3
- `product_type`: `DEL` 3
- `event_type`: `5-Flood` 3
- `obj_desc`: `Riverine flood` 3
- `notation`: `Flooded area` 3
- `det_method`: `Photo-interpretation` 3
- `dmg_src_name`: `Sentinel-2` 3

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr662/emsr662-observed-event/emsr662-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR662](../README.md).
- AOI outlines: `aoi_number` joins [emsr662-analysis-extent](../emsr662-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR662' selects these rows.
