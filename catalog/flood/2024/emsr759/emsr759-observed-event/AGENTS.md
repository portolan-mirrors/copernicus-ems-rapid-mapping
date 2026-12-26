# emsr759-observed-event: agent guide

EMSR759, Flood on the Danube in Hungary, Austria, and Slovakia (Hungary, Austria, Slovakia), activated 2024-09-14. AOIs: 01 Esztergom, 02 Komarno.

Layers `floodDepthA`, `observedEventA`, `maximumFloodExtentA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR759_AOI01_DEL_MONIT01_v1.zip`, `EMSR759_AOI01_DEL_PRODUCT_v1.zip`, `EMSR759_AOI02_DEL_MONIT01_v1.zip`, `EMSR759_AOI02_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 7,191; `observedEventA` 952; `maximumFloodExtentA` 632
- `product_type`: `DEL` 8,775
- `event_type`: `<null>` 7,191; `5-Flood` 1,584
- `obj_desc`: `Estimated Flood Depth` 7,191; `Riverine flood` 1,584
- `notation`: `<null>` 7,191; `Flooded area` 841; `Maximum flood extent` 632; `Flood trace` 111
- `det_method`: `Semi-automatic extraction` 8,666; `Photo-interpretation` 109
- `dmg_src_name`: `Not Applicable` 7,367; `GeoEye-1` 746; `Sentinel-1` 420; `<null>` 242
- `value`: `4.00 - 6.00` 2,126; `Below 0.50` 1,812; `0.50 - 1.00` 1,629; `<null>` 1,584; `1.00 - 2.00` 965; `2.00 - 4.00` 659

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr759/emsr759-observed-event/emsr759-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR759](../README.md).
- AOI outlines: `aoi_number` joins [emsr759-analysis-extent](../emsr759-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR759' selects these rows.
