# emsr776-observed-event: agent guide

EMSR776, Flood in Panama (Panama), activated 2024-11-05. AOIs: 01 Tonosi.

Layers `floodDepthA`, `observedEventA`, `maximumFloodExtentA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR776_AOI01_DEL_MONIT01_v1.zip`, `EMSR776_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 345; `observedEventA` 227; `maximumFloodExtentA` 112
- `product_type`: `DEL` 684
- `event_type`: `<null>` 345; `5-Flood` 339
- `obj_desc`: `Estimated Flood Depth` 345; `Flash flood` 339
- `notation`: `<null>` 345; `Flooded area` 227; `Maximum flood extent` 112
- `det_method`: `Semi-automatic extraction` 684
- `dmg_src_name`: `Not Applicable` 457; `COSMO-SkyMed Second Generation` 227
- `value`: `<null>` 339; `Below 0.50` 270; `0.50 - 1.00` 54; `1.00 - 2.00` 12; `2.00 - 4.00` 7; `4.00 - 6.00` 2

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr776/emsr776-observed-event/emsr776-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR776](../README.md).
- AOI outlines: `aoi_number` joins [emsr776-analysis-extent](../emsr776-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR776' selects these rows.
