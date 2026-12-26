# emsr793-observed-event: agent guide

EMSR793, Tropical Cyclone JUDE in Mozambique (Mozambique), activated 2025-03-10. AOIs: 01 Monapo, 02 Mogincual.

Layers `floodDepthA`, `observedEventA`, `maximumFloodExtentA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR793_AOI01_DEL_MONIT01_v1.zip`, `EMSR793_AOI01_DEL_PRODUCT_v1.zip`, `EMSR793_AOI02_DEL_MONIT01_v1.zip`, `EMSR793_AOI02_DEL_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 10,017; `observedEventA` 1,207; `maximumFloodExtentA` 685
- `product_type`: `DEL` 11,909
- `event_type`: `<null>` 10,017; `5-Flood` 1,892
- `obj_desc`: `Estimated Flood Depth` 10,017; `Riverine flood` 1,452; `Coastal flood` 440
- `notation`: `<null>` 10,017; `Flooded area` 1,207; `Maximum flood extent` 685
- `det_method`: `Semi-automatic extraction` 11,909
- `dmg_src_name`: `Not Applicable` 10,702; `COSMO-SkyMed Second Generation` 1,207
- `value`: `Below 0.50` 5,332; `0.50 - 1.00` 2,458; `<null>` 1,892; `1.00 - 2.00` 1,431; `2.00 - 4.00` 682; `4.00 - 6.00` 114

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2025/emsr793/emsr793-observed-event/emsr793-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR793](../README.md).
- AOI outlines: `aoi_number` joins [emsr793-analysis-extent](../emsr793-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR793' selects these rows.
