# emsr755-observed-event: agent guide

EMSR755, Flood in Brandenbourg, Germany (Germany), activated 2024-09-13. AOIs: 01 Guben.

Layers `floodDepthA`, `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR755_AOI01_DEL_MONIT01_v1.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 209; `observedEventA` 29
- `product_type`: `DEL` 238
- `event_type`: `<null>` 209; `5-Flood` 29
- `obj_desc`: `Estimated Flood Depth` 209; `Riverine flood` 29
- `notation`: `<null>` 209; `Flooded area` 29
- `det_method`: `Semi-automatic extraction` 238
- `dmg_src_name`: `Not Applicable` 209; `COSMO-SkyMed` 29
- `value`: `2.00 - 4.00` 55; `Below 0.50` 52; `0.50 - 1.00` 51; `1.00 - 2.00` 50; `<null>` 29; `4.00 - 6.00` 1

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr755/emsr755-observed-event/emsr755-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR755](../README.md).
- AOI outlines: `aoi_number` joins [emsr755-analysis-extent](../emsr755-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR755' selects these rows.
