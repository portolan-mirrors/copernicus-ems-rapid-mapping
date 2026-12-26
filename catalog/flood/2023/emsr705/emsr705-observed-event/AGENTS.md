# emsr705-observed-event: agent guide

EMSR705, Flood in Tuscany region, Italy (Italy), activated 2023-11-03. AOIs: 01 Prato, 02 Fucecchio, 03 Pontedera, 04 Quarrata, 06 Montemurlo, 08 Orentano.

Layers `waterDepthA`, `waterExtentA`, `observedEventA`, `maximumWaterExtentA`, `observedEventP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR705_AOI01_DEL_PRODUCT_v2.zip`, `EMSR705_AOI02_DEL_MONIT01_v3.zip`, `EMSR705_AOI02_DEL_PRODUCT_v3.zip`, `EMSR705_AOI03_DEL_MONIT01_v3.zip`, `EMSR705_AOI03_DEL_MONIT02_v3.zip`, `EMSR705_AOI03_DEL_PRODUCT_v3.zip`, `EMSR705_AOI04_GRA_PRODUCT_v1.zip`, `EMSR705_AOI06_GRA_PRODUCT_v2.zip`, `EMSR705_AOI08_DEL_MONIT01_v2.zip`, `EMSR705_AOI08_DEL_PRODUCT_v3.zip`.

Rows by value:

- `source_layer`: `waterDepthA` 3,471; `waterExtentA` 1,521; `observedEventA` 1,455; `maximumWaterExtentA` 607; `observedEventP` 6
- `product_type`: `DEL` 6,762; `GRA` 298
- `event_type`: `<null>` 5,599; `5-Flood` 1,461
- `obj_desc`: `Water Depth` 3,471; `Water Extent` 1,521; `Riverine flood` 1,261; `Maximum Water Extent` 607; `Flash flood` 200
- `notation`: `<null>` 3,471; `Not Applicable` 2,213; `Flooded area` 1,223; `Flood trace` 147; `Dike breach` 6
- `det_method`: `Semi-automatic extraction` 6,762; `Photo-interpretation` 298
- `dmg_src_name`: `Not Applicable` 5,599; `COSMO-SkyMed` 999; `Pleiades-1A-1B` 298; `Sentinel-1` 164
- `value`: `<null>` 3,589; `0.15 - 0.50` 2,097; `0.50 - 1.00` 745; `1.00 - 2.00` 432; `2.00 - 4.00` 167; `4.00 - 6.00` 30

`notation` = `Not Applicable` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr705/emsr705-observed-event/emsr705-observed-event.parquet')
WHERE "notation" = 'Not Applicable'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR705](../README.md).
- AOI outlines: `aoi_number` joins [emsr705-analysis-extent](../emsr705-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR705' selects these rows.
