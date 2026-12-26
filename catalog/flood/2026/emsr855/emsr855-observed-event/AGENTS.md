# emsr855-observed-event: agent guide

EMSR855, Flood in  Italy (Italy), activated 2026-01-06. AOIs: 01 Aniene River.

Layers `floodDepthA`, `modelledEventA`, `maximumFloodExtentA`, `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR855_AOI01_DEL_MONIT01_v1.zip`, `EMSR855_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 8,185; `modelledEventA` 1,337; `maximumFloodExtentA` 875; `observedEventA` 130
- `product_type`: `DEL` 10,527
- `event_type`: `<null>` 8,185; `5-Flood` 2,342
- `obj_desc`: `Estimated Flood Depth` 8,185; `Riverine flood` 2,342
- `notation`: `<null>` 8,185; `Flooded area` 1,467; `Maximum flood extent` 875
- `det_method`: `Modelling` 10,397; `Semi-automatic extraction` 130
- `dmg_src_name`: `Not Applicable` 10,397; `Sentinel-1` 130
- `value`: `Below 0.50` 2,968; `<null>` 2,342; `2.00 to 4.00` 1,837; `1.00 to 2.00` 1,308; `Above 4.00` 1,098; `0.50 to 1.00` 974

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr855/emsr855-observed-event/emsr855-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR855](../README.md).
- AOI outlines: `aoi_number` joins [emsr855-analysis-extent](../emsr855-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR855' selects these rows.
