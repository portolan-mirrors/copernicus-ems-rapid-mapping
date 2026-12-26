# emsr697-observed-event: agent guide

EMSR697, Flood in Thessaly and Sterea Ellada regions, Greece (Greece), activated 2023-09-26. AOIs: 01 Lamia, 04 Istiaia.

Layers `waterDepthA`, `waterExtentA`, `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR697_AOI01_DEL_PRODUCT_v3.zip`, `EMSR697_AOI04_DEL_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `waterDepthA` 6,232; `waterExtentA` 210; `observedEventA` 176
- `product_type`: `DEL` 6,618
- `event_type`: `<null>` 6,442; `5-Flood` 176
- `obj_desc`: `Water Depth` 6,232; `Water Extent` 210; `Flash flood` 109; `Riverine flood` 67
- `notation`: `<null>` 6,232; `Flooded area` 176; `Not Applicable` 113; `997` 97
- `det_method`: `Semi-automatic extraction` 6,618
- `dmg_src_name`: `Not Applicable` 6,442; `COSMO-SkyMed` 109; `PAZ-1` 67
- `value`: `0.50 - 1.00` 3,301; `1.00 - 2.00` 1,813; `2.00 - 4.00` 634; `<null>` 386; `4.00 - 6.00` 285; `0.15 - 0.50` 141; `above 6.00` 58

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr697/emsr697-observed-event/emsr697-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR697](../README.md).
- AOI outlines: `aoi_number` joins [emsr697-analysis-extent](../emsr697-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR697' selects these rows.
