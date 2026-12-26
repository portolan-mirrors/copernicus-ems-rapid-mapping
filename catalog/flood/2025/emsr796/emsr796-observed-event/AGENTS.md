# emsr796-observed-event: agent guide

EMSR796, Flood In Ecuador (Ecuador), activated 2025-03-18. AOIs: 01 Celica, 02 Portovelo, 03 San Roque, 04 Chaguarpamba, 05 Balsas, 06 Milagro, 07 Olmedo.

Layers `observedEventA`, `floodDepthA`, `maximumFloodExtentA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR796_AOI01_GRA_MONIT01_v1.zip`, `EMSR796_AOI01_GRA_MONIT02_v1.zip`, `EMSR796_AOI01_GRA_PRODUCT_v2.zip`, `EMSR796_AOI02_GRA_MONIT01_v1.zip`, `EMSR796_AOI02_GRA_MONIT02_v1.zip`, `EMSR796_AOI02_GRA_PRODUCT_v1.zip`, `EMSR796_AOI03_GRA_MONIT01_v2.zip`, `EMSR796_AOI03_GRA_MONIT02_v1.zip`, `EMSR796_AOI03_GRA_PRODUCT_v1.zip`, `EMSR796_AOI04_GRA_PRODUCT_v1.zip`, `EMSR796_AOI05_DEL_PRODUCT_v1.zip`, `EMSR796_AOI05_GRA_PRODUCT_v1.zip`, `EMSR796_AOI06_DEL_MONIT01_v2.zip`, `EMSR796_AOI06_DEL_MONIT02_v1.zip`, `EMSR796_AOI06_DEL_PRODUCT_v1.zip`, `EMSR796_AOI07_GRA_MONIT01_v1.zip`, `EMSR796_AOI07_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `observedEventA` 5,971; `floodDepthA` 289; `maximumFloodExtentA` 99
- `product_type`: `GRA` 5,442; `DEL` 917
- `event_type`: `6-Mass Movement` 5,505; `5-Flood` 565; `<null>` 289
- `obj_desc`: `Landslide` 5,465; `Estimated Flood Depth` 289; `Coastal flood` 263; `Flash flood` 180; `Riverine flood` 122; `Mudflow` 31; `Debris, Rockfall` 9
- `notation`: `Not Applicable` 5,505; `Flood trace` 301; `<null>` 289; `Flooded area` 165; `Maximum flood extent` 99
- `det_method`: `Photo-interpretation` 4,630; `Semi-automatic extraction` 1,729
- `dmg_src_name`: `Pleiades Neo` 5,376; `Not Applicable` 388; `WorldView-3` 338; `ICEYE` 97; `Pleiades-1A-1B` 93; `COSMO-SkyMed Second Generation` 67
- `value`: `<null>` 6,070; `Below 0.50` 206; `0.50 - 1.00` 58; `1.00 - 2.00` 21; `2.00 - 4.00` 4

`notation` = `Not Applicable` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr796/emsr796-observed-event/emsr796-observed-event.parquet')
WHERE "notation" = 'Not Applicable'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR796](../README.md).
- AOI outlines: `aoi_number` joins [emsr796-analysis-extent](../emsr796-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR796' selects these rows.
