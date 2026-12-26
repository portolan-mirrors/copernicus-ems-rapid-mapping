# emsr853-observed-event: agent guide

EMSR853, Flood in  Bolivia (Bolivia), activated 2025-12-16. AOIs: 01 Portachuelo, 02 Santa Rosa del Sara, 04 El Torno, 06 Montero, 07 Warnes, 08 La Caranda.

Layers `floodDepthA`, `observedEventA`, `modelledEventA`, `maximumFloodExtentA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR853_AOI01_DEL_PRODUCT_v1.zip`, `EMSR853_AOI02_DEL_MONIT01_v1.zip`, `EMSR853_AOI02_DEL_PRODUCT_v2.zip`, `EMSR853_AOI04_GRA_MONIT01_v1.zip`, `EMSR853_AOI04_GRA_PRODUCT_v1.zip`, `EMSR853_AOI06_GRA_MONIT01_v1.zip`, `EMSR853_AOI06_GRA_PRODUCT_v1.zip`, `EMSR853_AOI07_DEL_PRODUCT_v1.zip`, `EMSR853_AOI08_DEL_MONIT01_v1.zip`, `EMSR853_AOI08_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 2,059; `observedEventA` 1,547; `modelledEventA` 1,153; `maximumFloodExtentA` 352
- `product_type`: `DEL` 4,229; `GRA` 882
- `event_type`: `5-Flood` 3,004; `<null>` 2,059; `6-Mass Movement` 48
- `obj_desc`: `Riverine flood` 2,467; `Estimated Flood Depth` 2,059; `Flash flood` 537; `Landslide` 48
- `notation`: `<null>` 2,059; `Flooded area` 1,850; `Flood trace` 802; `Maximum flood extent` 352; `Not Applicable` 48
- `det_method`: `Modelling` 3,564; `Photo-interpretation` 877; `Semi-automatic extraction` 670
- `dmg_src_name`: `Not Applicable` 3,564; `WorldView-3` 537; `COSMO-SkyMed` 315; `Legion` 310; `PAZ-1` 309; `Sentinel-1` 41; `Pleiades-1A-1B` 35
- `value`: `<null>` 3,052; `Below 0.50` 1,440; `0.50 to 1.00` 444; `1.00 to 2.00` 139; `2.00 to 4.00` 36

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr853/emsr853-observed-event/emsr853-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR853](../README.md).
- AOI outlines: `aoi_number` joins [emsr853-analysis-extent](../emsr853-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR853' selects these rows.
