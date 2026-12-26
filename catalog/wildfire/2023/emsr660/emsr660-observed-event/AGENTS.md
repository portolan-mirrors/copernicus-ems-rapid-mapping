# emsr660-observed-event: agent guide

EMSR660, Forest fire in Ulricehamn region, Sweden (Sweden), activated 2023-05-10. AOIs: 01 Nitta.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR660_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 1
- `product_type`: `DEL` 1
- `event_type`: `8-Wildfire` 1
- `obj_desc`: `Forest Fire` 1
- `notation`: `Burnt area` 1
- `det_method`: `Photo-interpretation` 1
- `dmg_src_name`: `Pleiades Neo` 1

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr660/emsr660-observed-event/emsr660-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR660](../README.md).
- AOI outlines: `aoi_number` joins [emsr660-analysis-extent](../emsr660-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR660' selects these rows.
