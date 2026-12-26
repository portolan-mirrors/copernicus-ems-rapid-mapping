# emsr903-observed-event: agent guide

EMSR903, Wildfire in Le Kef and Beja Governorates, Tunisia (Tunisia), activated 2026-07-24. AOIs: 01 Le Kef.

Layers `observedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR903_AOI01_DEL_MONIT01_v1.zip`, `EMSR903_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 762; `observedEventP` 16; `observedEventL` 1
- `product_type`: `DEL` 779
- `event_type`: `8-Wildfire` 779
- `obj_desc`: `Forest Fire` 779
- `notation`: `Burnt area` 762; `Active Flames` 16; `Fire Fronts` 1
- `det_method`: `Semi-automatic extraction` 762; `Photo-interpretation` 17
- `dmg_src_name`: `Sentinel-2` 779

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr903/emsr903-observed-event/emsr903-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR903](../README.md).
- AOI outlines: `aoi_number` joins [emsr903-analysis-extent](../emsr903-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR903' selects these rows.
