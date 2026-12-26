# emsr706-observed-event: agent guide

EMSR706, Flood in northern France (France), activated 2023-11-07. AOIs: 01 Calais, 02 Desvres, 03 Lumbres, 04 Nordausques, 05 Wormhout, 07 Montreuil-sur-Mer.

Layers `waterDepthA`, `waterExtentA`, `observedEventA`, `maximumWaterExtentA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR706_AOI01_DEL_PRODUCT_v4.zip`, `EMSR706_AOI01_FEP_PRODUCT_v1.zip`, `EMSR706_AOI02_DEL_MONIT01_v2.zip`, `EMSR706_AOI02_DEL_PRODUCT_v2.zip`, `EMSR706_AOI03_DEL_MONIT01_v3.zip`, `EMSR706_AOI03_DEL_PRODUCT_v2.zip`, `EMSR706_AOI04_DEL_MONIT01_v2.zip`, `EMSR706_AOI04_DEL_MONIT02_v2.zip`, `EMSR706_AOI04_DEL_PRODUCT_v2.zip`, `EMSR706_AOI05_DEL_MONIT01_v2.zip`, `EMSR706_AOI05_DEL_PRODUCT_v2.zip`, `EMSR706_AOI07_DEL_MONIT01_v2.zip`, `EMSR706_AOI07_DEL_MONIT02_v2.zip`, `EMSR706_AOI07_DEL_MONIT03_v2.zip`, `EMSR706_AOI07_DEL_MONIT04_v2.zip`, `EMSR706_AOI07_DEL_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `waterDepthA` 13,299; `waterExtentA` 5,652; `observedEventA` 4,611; `maximumWaterExtentA` 3,911
- `product_type`: `DEL` 27,239; `FEP` 234
- `event_type`: `<null>` 22,862; `5-Flood` 4,611
- `obj_desc`: `Water Depth` 13,299; `Water Extent` 5,652; `Riverine flood` 4,611; `Maximum Water Extent` 3,911
- `notation`: `<null>` 13,299; `Not Applicable` 8,131; `Flooded area` 6,003; `997` 40
- `det_method`: `Semi-automatic extraction` 27,239; `Photo-interpretation` 234
- `dmg_src_name`: `Not Applicable` 22,862; `COSMO-SkyMed` 2,721; `Sentinel-1` 744; `SPOT-6-7` 605; `PAZ-1` 329; `TERRASAR-X` 111; `RADARSAT-2` 101
- `value`: `<null>` 14,174; `0.15 - 0.50` 7,065; `0.50 - 1.00` 4,456; `1.00 - 2.00` 1,503; `2.00 - 4.00` 271; `4.00 - 6.00` 4

`notation` = `Not Applicable` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr706/emsr706-observed-event/emsr706-observed-event.parquet')
WHERE "notation" = 'Not Applicable'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR706](../README.md).
- AOI outlines: `aoi_number` joins [emsr706-analysis-extent](../emsr706-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR706' selects these rows.
