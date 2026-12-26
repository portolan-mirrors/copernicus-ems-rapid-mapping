# emsr744-observed-event: agent guide

EMSR744, Wildfire in Evia Island, Central Greece, Greece (Greece), activated 2024-08-01. AOIs: 01 Pissonas.

Layers `observedEventA`, `previousObservedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR744_AOI01_DEL_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `observedEventA` 14; `previousObservedEventA` 1
- `product_type`: `DEL` 15
- `event_type`: `8-Wildfire` 15
- `obj_desc`: `Forest Fire` 15
- `notation`: `Burnt area` 14; `Previous burnt area` 1
- `det_method`: `Photo-interpretation` 15
- `dmg_src_name`: `GeoEye-1` 14; `Sentinel-2` 1

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr744/emsr744-observed-event/emsr744-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR744](../README.md).
- AOI outlines: `aoi_number` joins [emsr744-analysis-extent](../emsr744-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR744' selects these rows.
