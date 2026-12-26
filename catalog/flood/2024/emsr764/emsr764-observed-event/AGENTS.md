# emsr764-observed-event: agent guide

EMSR764, Flood in Lower Austria, Austria (Austria), activated 2024-09-22. AOIs: 01 Mank, 02 Lilienfeld, 03 Gaming, 04 Frankenfels.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR764_AOI01_GRA_PRODUCT_v1.zip`, `EMSR764_AOI02_GRA_PRODUCT_v2.zip`, `EMSR764_AOI03_GRA_PRODUCT_v2.zip`, `EMSR764_AOI04_GRA_MONIT01_v1.zip`, `EMSR764_AOI04_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 909
- `product_type`: `GRA` 909
- `event_type`: `5-Flood` 813; `6-Mass Movement` 96
- `obj_desc`: `Riverine flood` 813; `Landslide` 96
- `notation`: `Flood trace` 730; `Not Applicable` 96; `Flooded area` 83
- `det_method`: `Photo-interpretation` 909
- `dmg_src_name`: `WorldView-3` 888; `Pleiades-1A-1B` 21

`notation` = `Flood trace` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr764/emsr764-observed-event/emsr764-observed-event.parquet')
WHERE "notation" = 'Flood trace'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR764](../README.md).
- AOI outlines: `aoi_number` joins [emsr764-analysis-extent](../emsr764-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR764' selects these rows.
