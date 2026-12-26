# emsr708-observed-event: agent guide

EMSR708, Flood in Belgium (Belgium), activated 2023-11-10. AOIs: 01 Westhoek, 02 Kachtem, 03 Moorsele Wevelgem.

Layers `waterDepthA`, `maximumWaterExtentA`, `waterExtentA`, `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR708_AOI01_DEL_MONIT01_v3.zip`, `EMSR708_AOI01_DEL_MONIT02_v2.zip`, `EMSR708_AOI01_DEL_MONIT03_v2.zip`, `EMSR708_AOI01_DEL_PRODUCT_v3.zip`, `EMSR708_AOI02_DEL_MONIT01_v3.zip`, `EMSR708_AOI03_DEL_MONIT01_v3.zip`, `EMSR708_AOI03_DEL_MONIT02_v3.zip`, `EMSR708_AOI03_DEL_PRODUCT_v3.zip`.

Rows by value:

- `source_layer`: `waterDepthA` 236,373; `maximumWaterExtentA` 3,776; `waterExtentA` 3,615; `observedEventA` 1,406
- `product_type`: `DEL` 245,170
- `event_type`: `<null>` 243,764; `5-Flood` 1,406
- `obj_desc`: `Water Depth` 236,373; `Maximum Water Extent` 3,776; `Water Extent` 3,615; `Riverine flood` 1,406
- `notation`: `<null>` 236,373; `Not Applicable` 7,391; `Flooded area` 1,406
- `det_method`: `Semi-automatic extraction` 245,170
- `dmg_src_name`: `Not Applicable` 243,764; `COSMO-SkyMed` 571; `PAZ-1` 508; `Sentinel-1` 327
- `value`: `0.50 - 1.00` 103,398; `0.15 - 0.50` 80,397; `1.00 - 2.00` 50,183; `<null>` 8,797; `2.00 - 4.00` 2,372; `4.00 - 6.00` 23

`notation` = `Not Applicable` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr708/emsr708-observed-event/emsr708-observed-event.parquet')
WHERE "notation" = 'Not Applicable'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR708](../README.md).
- AOI outlines: `aoi_number` joins [emsr708-analysis-extent](../emsr708-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR708' selects these rows.
