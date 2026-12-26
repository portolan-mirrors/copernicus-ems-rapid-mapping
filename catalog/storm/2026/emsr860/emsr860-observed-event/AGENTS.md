# emsr860-observed-event: agent guide

EMSR860, Storm in Leinster Province, Ireland (Ireland), activated 2026-01-27. AOIs: 02 County Kilkenny.

Layers `floodDepthA`, `modelledEventA`, `maximumFloodExtentA`, `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR860_AOI02_DEL_MONIT01_v1.zip`, `EMSR860_AOI02_DEL_MONIT02_v1.zip`, `EMSR860_AOI02_DEL_MONIT03_v1.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 19,393; `modelledEventA` 7,080; `maximumFloodExtentA` 4,569; `observedEventA` 2,047
- `product_type`: `DEL` 33,089
- `event_type`: `<null>` 19,393; `5-Flood` 13,696
- `obj_desc`: `Estimated Flood Depth` 19,393; `Riverine flood` 13,696
- `notation`: `<null>` 19,393; `Flooded area` 9,127; `Maximum flood extent` 4,569
- `det_method`: `Modelling` 26,752; `Semi-automatic extraction` 6,337
- `dmg_src_name`: `Not Applicable` 31,042; `Sentinel-1` 1,687; `TerraSAR-X` 360
- `value`: `<null>` 13,696; `Below 0.50` 8,947; `0.50 to 1.00` 4,559; `1.00 to 2.00` 3,350; `2.00 to 4.00` 2,261; `Above 4.00` 276

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2026/emsr860/emsr860-observed-event/emsr860-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR860](../README.md).
- AOI outlines: `aoi_number` joins [emsr860-analysis-extent](../emsr860-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR860' selects these rows.
