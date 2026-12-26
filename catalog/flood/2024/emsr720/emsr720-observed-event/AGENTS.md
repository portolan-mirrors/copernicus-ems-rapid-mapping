# emsr720-observed-event: agent guide

EMSR720, Flood in Rio Grande Do Sul State, Brazil (Brazil), activated 2024-05-03. AOIs: 01 Guapore, 02 Encantado, 03 Roca Sales, 04 Das Antas Dam, 05 Santa Tereza.

Layers `floodDepthA`, `observedEventA`, `maximumFloodExtentA`, `observedEventP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR720_AOI01_DEL_MONIT01_v1.zip`, `EMSR720_AOI01_DEL_PRODUCT_v1.zip`, `EMSR720_AOI01_GRA_MONIT01_v1.zip`, `EMSR720_AOI01_GRA_PRODUCT_v1.zip`, `EMSR720_AOI02_DEL_MONIT01_v1.zip`, `EMSR720_AOI02_DEL_PRODUCT_v1.zip`, `EMSR720_AOI02_GRA_PRODUCT_v1.zip`, `EMSR720_AOI03_DEL_PRODUCT_v1.zip`, `EMSR720_AOI03_GRA_PRODUCT_v1.zip`, `EMSR720_AOI04_GRA_MONIT01_v1.zip`, `EMSR720_AOI04_GRA_PRODUCT_v1.zip`, `EMSR720_AOI05_DEL_MONIT01_v1.zip`, `EMSR720_AOI05_DEL_PRODUCT_v1.zip`, `EMSR720_AOI05_GRA_MONIT01_v3.zip`, `EMSR720_AOI05_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 9,409; `observedEventA` 1,987; `maximumFloodExtentA` 312; `observedEventP` 1
- `product_type`: `DEL` 10,354; `GRA` 1,355
- `event_type`: `<null>` 9,409; `5-Flood` 1,803; `6-Mass Movement` 497
- `obj_desc`: `Estimated Flood Depth` 9,409; `Riverine flood` 1,803; `Landslide` 497
- `notation`: `<null>` 9,409; `Flooded area` 1,235; `Not Applicable` 497; `Maximum flood extent` 312; `Flood trace` 255; `Dike breach` 1
- `det_method`: `Semi-automatic extraction` 10,355; `Photo-interpretation` 1,354
- `dmg_src_name`: `Not Applicable` 9,721; `Pleiades Neo` 978; `RADARSAT-2` 313; `PAZ-1` 206; `GeoEye-1` 204; `WorldView-3` 173; `COSMO-SkyMed Second Generation` 114
- `value`: `0.50 - 1.00` 3,445; `1.00 - 2.00` 2,458; `<null>` 2,300; `Below 0.50` 2,028; `2.00 - 4.00` 940; `4.00 - 6.00` 538

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr720/emsr720-observed-event/emsr720-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR720](../README.md).
- AOI outlines: `aoi_number` joins [emsr720-analysis-extent](../emsr720-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR720' selects these rows.
