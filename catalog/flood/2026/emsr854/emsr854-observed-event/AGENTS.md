# emsr854-observed-event: agent guide

EMSR854, Flood in Bosnia and Herzegovina (Bosnia and Herzegovina), activated 2026-01-05. AOIs: 02 Capljina.

Layers `floodDepthA`, `modelledEventA`, `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR854_AOI02_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 1,337; `modelledEventA` 447; `observedEventA` 60
- `product_type`: `DEL` 1,844
- `event_type`: `<null>` 1,337; `5-Flood` 507
- `obj_desc`: `Estimated Flood Depth` 1,337; `Riverine flood` 507
- `notation`: `<null>` 1,337; `Flooded area` 507
- `det_method`: `Modelling` 1,784; `Semi-automatic extraction` 60
- `dmg_src_name`: `Not Applicable` 1,784; `COSMO-SkyMed` 60
- `value`: `Below 0.50` 601; `<null>` 507; `0.50 to 1.00` 280; `2.00 to 4.00` 186; `1.00 to 2.00` 167; `Above 4.00` 103

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr854/emsr854-observed-event/emsr854-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR854](../README.md).
- AOI outlines: `aoi_number` joins [emsr854-analysis-extent](../emsr854-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR854' selects these rows.
